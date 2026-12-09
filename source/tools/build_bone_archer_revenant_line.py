"""Build a fresh armoured-revenant Bone Archer model line for Bedrock geometry."""
from __future__ import annotations
import json, math, random
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
RP = ROOT / 'src' / 'RP'
GEO_DIR = RP / 'models' / 'entity'
TEX_DIR = RP / 'textures' / 'entity' / 'bone_archer_forms'

# 8x8 atlas of hand-painted 32px material swatches. Material indices are stable across forms.
MATERIAL_NAMES = [
    'obsidian', 'black_iron', 'violet_steel', 'antique_gold',
    'aged_bone', 'mourning_cloth', 'soul_light', 'dark_leather',
    'rune_etching', 'blood_crimson', 'spectral_ice', 'pale_silver',
    'deep_plum', 'rusted_iron', 'pale_gold', 'smoke_glass'
]
PALETTES = {
 'standard': [(25,24,39),(46,48,67),(78,61,116),(160,125,73),(178,169,146),(52,34,58),(176,76,255),(72,47,41),(124,80,190),(112,31,57),(100,160,190),(164,173,190),(43,24,55),(84,61,58),(198,158,91),(40,44,60)],
 'spectral': [(23,37,54),(39,66,83),(67,117,145),(132,171,177),(177,205,205),(28,57,76),(75,223,255),(55,77,82),(91,210,235),(42,100,123),(104,231,255),(196,226,232),(24,58,75),(62,91,99),(178,220,223),(25,55,76)],
 'royal': [(28,22,42),(56,39,71),(91,61,117),(202,157,75),(196,181,145),(48,27,52),(196,131,255),(83,49,43),(156,107,194),(113,40,67),(145,132,203),(203,195,176),(44,24,61),(91,66,62),(224,184,94),(50,40,66)],
 'corrupted': [(30,20,31),(58,34,48),(95,38,62),(153,104,75),(153,137,125),(49,24,38),(255,51,84),(69,39,38),(172,37,70),(185,30,50),(126,54,92),(183,154,145),(54,22,44),(110,54,46),(196,123,78),(38,26,39)],
}

# Texture uses chipped edges, scuffs, cloth grain, forged rivets and restrained emissive motifs.
def make_atlas(style: str, out: Path):
    palette = PALETTES[style]
    im = Image.new('RGBA',(256,256),(0,0,0,0))
    d = ImageDraw.Draw(im)
    rng = random.Random({'standard':101,'spectral':202,'royal':303,'corrupted':404}[style])
    for idx, base in enumerate(palette):
        tx=(idx%8)*32; ty=(idx//8)*32
        d.rectangle((tx,ty,tx+31,ty+31), fill=(*base,255))
        # fine material grain
        for _ in range(115):
            x=rng.randint(tx+1,tx+30); y=rng.randint(ty+1,ty+30)
            v=rng.choice([-25,-16,-9,8,13,20])
            col=tuple(max(0,min(255,c+v)) for c in base)+(255,)
            d.point((x,y),fill=col)
        # rim wear on forged/plate materials
        if idx in (0,1,2,3,8,9,11,13,14):
            d.line((tx+2,ty+3,tx+29,ty+3),fill=tuple(min(255,c+48) for c in base)+(255,),width=1)
            d.line((tx+2,ty+4,tx+2,ty+28),fill=tuple(min(255,c+23) for c in base)+(255,),width=1)
            for xx,yy in ((5,7),(26,9),(7,25),(24,26)):
                d.ellipse((tx+xx-1,ty+yy-1,tx+xx+1,ty+yy+1),fill=tuple(min(255,c+65) for c in base)+(255,))
        # cloth weave and torn thread highlights
        if idx in (5,7,12):
            for n in range(3,31,5):
                d.line((tx+1,ty+n,tx+30,ty+n),fill=tuple(min(255,c+14) for c in base)+(255,),width=1)
            for _ in range(8):
                x=rng.randint(tx+3,tx+27); y=rng.randint(ty+3,ty+27)
                d.line((x,y,x+rng.randint(2,5),y+rng.randint(1,3)),fill=tuple(min(255,c+28) for c in base)+(255,),width=1)
        # soul tile: layered glow bands + bright fracture glyphs
        if idx==6:
            glow=tuple(min(255,int(c*1.25+30)) for c in base)+(255,)
            d.ellipse((tx+5,ty+5,tx+26,ty+26),outline=glow,width=2)
            d.ellipse((tx+9,ty+9,tx+22,ty+22),outline=tuple(min(255,c+45) for c in base)+(255,),width=2)
            d.line((tx+16,ty+2,tx+16,ty+30),fill=tuple(min(255,c+55) for c in base)+(255,),width=1)
            d.line((tx+2,ty+16,tx+30,ty+16),fill=tuple(min(255,c+55) for c in base)+(255,),width=1)
        # bone / silver: etched hairlines rather than broad exposed bone
        if idx in (4,11):
            d.line((tx+7,ty+7,tx+24,ty+24),fill=tuple(max(0,c-36) for c in base)+(255,),width=1)
            d.line((tx+24,ty+7,tx+7,ty+24),fill=tuple(max(0,c-36) for c in base)+(255,),width=1)
    im.save(out)

def uv_faces(mat: int):
    x=(mat%8)*32+4; y=(mat//8)*32+4
    # A small, detailed tile repeated across each face. Dimensions remain in the 256x256 atlas.
    return {face:{'uv':[x,y],'uv_size':[24,24]} for face in ('north','south','east','west','up','down')}

class Model:
    def __init__(self, style: str, stage: str, identifier: str):
        self.style=style; self.stage=stage; self.identifier=identifier
        self.bones=[]; self.by={}
    def bone(self,name,pivot,parent='root'):
        if name in self.by: return self.by[name]
        b={'name':name,'pivot':[round(float(x),3) for x in pivot],'cubes':[]}
        if parent: b['parent']=parent
        self.bones.append(b); self.by[name]=b; return b
    def cube(self,bone,origin,size,mat,rot=None,pivot=None,inflate=0):
        c={'origin':[round(float(x),3) for x in origin],'size':[round(float(x),3) for x in size],'uv':uv_faces(mat)}
        if rot is not None:
            c['rotation']=[round(float(x),3) for x in rot]
            c['pivot']=[round(float(x),3) for x in (pivot if pivot is not None else [origin[i]+size[i]/2 for i in range(3)])]
        if inflate: c['inflate']=inflate
        self.by[bone]['cubes'].append(c)
    def slab(self,bone,origin,size,mat,rot_z=0,pivot=None):
        if rot_z:
            self.cube(bone,origin,size,mat,rot=[0,0,rot_z],pivot=pivot)
        else:self.cube(bone,origin,size,mat)
    def rod(self,bone,a,b,width,depth,mat):
        # Cuboid beam between X/Y endpoints, preserving a true joined bow/arm silhouette.
        ax,ay,az=a; bx,by,bz=b
        dx=bx-ax; dy=by-ay; dz=bz-az
        length=math.sqrt(dx*dx+dy*dy)
        angle=-math.degrees(math.atan2(dx,dy))
        cx=(ax+bx)/2; cy=(ay+by)/2; cz=(az+bz)/2
        origin=[cx-width/2,cy-length/2,cz-depth/2]
        self.cube(bone,origin,[width,length,depth],mat,rot=[0,0,angle],pivot=[cx,cy,cz])
    def build(self):
        s=self.style; stage=self.stage
        spectral=s=='spectral'; royal=s=='royal'; corrupt=s=='corrupted'; standard=s=='standard'
        exalted=stage=='exalted'; asc=stage=='ascendant'
        # New rig: no legacy lattice/beak/arm/stilt/bow/shoulder bones.
        self.bone('root',(0,0,0),None)
        self.bone('torso_core',(0,23,0))
        self.bone('helm',(0,35,0),'torso_core')
        self.bone('helm_crest',(0,40,1),'helm')
        self.bone('shoulder_left',(-7.2,27,0),'torso_core')
        self.bone('shoulder_right',(7.2,27,0),'torso_core')
        self.bone('mantle',(0,24,3),'root')
        self.bone('mantle_left_tail',(-4.5,14,3),'mantle')
        self.bone('mantle_right_tail',(4.5,14,3),'mantle')
        self.bone('pelvis',(0,15,0),'torso_core')
        self.bone('tasset_left',(-3.5,14,0),'pelvis')
        self.bone('tasset_right',(3.5,14,0),'pelvis')
        self.bone('leg_left',(-3,12,0),'root')
        self.bone('leg_right',(3,12,0),'root')
        self.bone('arm_bow',(-6,26,0),'torso_core')
        self.bone('arm_draw',(6,26,0),'torso_core')
        self.bone('oathbow_stave',(-12,27,-8),'arm_bow')
        self.bone('bowstring',(-12,27,-7),'arm_bow')
        self.bone('drawn_arrow',(-7,31,-12),'arm_bow')
        self.bone('soul_reliquary',(0,24,-5),'torso_core')
        self.bone('back_sigil',(0,24,4),'mantle')
        self.bone('quiver_case',(5.0,27.0,5.0),'mantle')
        self.bone('quiver_fletching',(5.0,34.0,5.0),'quiver_case')
        # distinct form-only bones
        if spectral:
            self.bone('veil_wing_left',(-7,24,4),'mantle'); self.bone('veil_wing_right',(7,24,4),'mantle')
            self.bone('halo',(0,40,3),'helm_crest')
        if royal:
            self.bone('regalia_spire',(0,43,0),'helm_crest'); self.bone('royal_banner',(0,29,5),'mantle')
        if corrupt:
            self.bone('rift_growth_left',(-8,24,1),'shoulder_left'); self.bone('rift_growth_right',(7,29,1),'shoulder_right')
            self.bone('rift_tail',(2,9,4),'mantle')
        if exalted:
            self.bone('ascension_aura',(0,27,6),'root')

        # Core silhouette proportions: tall armoured hunter, not an exposed skeleton.
        metal=0 if not spectral else 1; plate=1 if not royal else 2
        cloth=5; gold=3 if (royal or standard) else 8; bone=4; soul=6; leather=7
        accent=9 if corrupt else (10 if spectral else (14 if royal else 8))
        silver=11
        # Legs: tapered boots, segmented greaves, knee guards.
        for side,sgn,bn in [('left',-1,'leg_left'),('right',1,'leg_right')]:
            x=sgn*3.1
            self.cube(bn,[x-1.15,0.8,-2.2],[2.3,12.5,4.4],leather)
            self.cube(bn,[x-1.35,2.0,-3.65],[2.7,7.6,1.0],metal,rot=[0,0,sgn*3],pivot=[x,5.8,-3.65])
            self.cube(bn,[x-1.65,8.7,-4.0],[3.3,3.2,1.45],plate,rot=[0,0,sgn*7],pivot=[x,10.2,-3.5])
            self.cube(bn,[x-1.6,1.0,-3.8],[3.2,2.2,1.65],0)
            self.cube(bn,[x-0.28,3.0,-4.25],[0.56,5.0,0.28],gold if royal else accent)
            self.cube(bn,[x-1.55,5.3,-4.3],[3.1,0.45,0.3],silver if spectral else plate)
            self.rod(bn,(x-1.1,8.2,-4.1),(x-0.5,11.2,-4.1),0.42,0.45,bone if standard else accent)
        # Pelvis and tassets.
        self.cube('pelvis',[-3.7,13.8,-2.8],[7.4,4.0,5.6],metal)
        self.cube('pelvis',[-3.9,14.2,-4.0],[7.8,2.3,1.25],plate)
        self.cube('pelvis',[-2.7,16.4,-4.2],[5.4,1.1,1.05],gold if royal else accent)
        self.cube('tasset_left',[-6.9,8.7,-3.9],[4.2,7.0,1.8],gold if royal else plate,rot=[0,0,-9],pivot=[-4.8,13,0])
        self.cube('tasset_right',[2.6,8.7,-3.9],[4.2,7.0,1.8],gold if royal else plate,rot=[0,0,9],pivot=[4.8,13,0])
        self.cube('tasset_left',[-6.8,9.2,-5.0],[2.0,5.6,0.55],cloth)
        self.cube('tasset_right',[4.8,9.2,-5.0],[2.0,5.6,0.55],cloth)
        # Torso underlayer and cuirass. Deep front-facing relief makes dark armour dominant.
        self.cube('torso_core',[-3.95,17.8,-2.8],[7.9,12.1,5.8],leather)
        self.cube('torso_core',[-4.15,19.2,-4.0],[8.3,9.5,1.7],metal)
        # Breastplate built as overlapping angled lames instead of one flat chest box.
        self.cube('torso_core',[-3.75,23.0,-5.35],[3.5,5.8,1.5],plate,rot=[0,0,-13],pivot=[-2.0,25.8,-5.35])
        self.cube('torso_core',[0.25,23.0,-5.35],[3.5,5.8,1.5],plate,rot=[0,0,13],pivot=[2.0,25.8,-5.35])
        self.cube('torso_core',[-2.8,20.2,-5.7],[5.6,2.0,1.15],metal)
        self.cube('torso_core',[-2.1,24.3,-6.55],[4.2,1.0,0.85],gold if royal else accent)
        # Short ribbed inlays sit at the flanks; armour remains visually dominant.
        for side,sgn in [('l',-1),('r',1)]:
            for i,y in enumerate((19.6,21.3,23.0)):
                self.cube('torso_core',[sgn*3.4-0.7,y,-5.95],[1.4,0.65,0.45],bone,rot=[0,0,sgn*14],pivot=[sgn*3.4,y+0.3,-5.95])
        self.cube('torso_core',[-3.4,18.4,-5.7],[6.8,1.25,1.0],plate)
        # Layered abdomen lames taper toward the waist.
        for i,(y,w) in enumerate(((17.4,6.6),(16.3,5.9),(15.3,5.2))):
            self.cube('torso_core',[-w/2,y,-4.6],[w,1.25,1.05],plate if i%2==0 else metal)
        # Shoulder silhouette: oversized shield pauldron left, narrower blade guard right.
        self.cube('shoulder_left',[-9.7,25.4,-1.8],[5.4,4.8,5.0],metal,rot=[0,0,-5],pivot=[-7.0,27.8,-1.8])
        self.cube('shoulder_left',[-10.2,27.1,-3.6],[5.0,2.4,2.0],plate,rot=[0,0,-13],pivot=[-7.7,28.3,-3.6])
        self.cube('shoulder_left',[-10.8,24.8,-3.6],[4.4,0.9,1.8],gold if royal else accent,rot=[0,0,12],pivot=[-8.6,25.2,-3.6])
        self.cube('shoulder_left',[-11.2,28.3,-0.6],[2.2,2.0,2.3],silver if spectral else plate,rot=[0,0,-22],pivot=[-10.1,29.0,0])
        self.rod('shoulder_left',(-9.8,29.0,-0.2),(-12.5,33.8,-0.6),0.95,1.2,gold if royal else (bone if standard else accent))
        self.rod('shoulder_left',(-11.1,26.0,-0.1),(-14.1,29.0,-0.2),0.72,0.95,accent)
        self.rod('shoulder_left',(-10.5,24.8,-4.4),(-11.2,20.4,-4.8),0.38,0.42,3 if royal else 11)
        self.cube('shoulder_left',[-11.8,19.7,-5.0],[1.2,1.4,0.45],8 if not royal else 14)
        self.cube('shoulder_left',[-9.5,25.8,-6.2],[0.55,0.65,0.25],soul)
        self.cube('shoulder_right',[6.2,26.5,-1.8],[3.4,3.5,4.2],metal)
        self.cube('shoulder_right',[6.8,27.8,-3.6],[3.0,1.6,1.8],plate,rot=[0,0,8],pivot=[8.2,28.5,-3.6])
        self.rod('shoulder_right',(8.5,28,0),(10.5,31,0),0.65,0.8,accent)
        # Arms: the bow hand clamps the centre grip; the draw hand is raised to the mask, not laid across the chest.
        self.rod('arm_bow',(-6.0,26.2,0),(-8.3,25.0,-3.4),1.45,1.9,metal)
        self.cube('arm_bow',[-9.3,24.1,-4.25],[1.9,1.7,1.8],plate,rot=[0,0,-12],pivot=[-8.3,25,-3.5])
        self.rod('arm_bow',(-8.8,25.0,-4.4),(-11.9,27.0,-7.0),1.15,1.4,plate)
        self.cube('arm_bow',[-12.9,25.8,-8.1],[2.35,2.0,1.75],gold if royal else silver)
        self.cube('arm_bow',[-12.9,26.0,-9.0],[2.25,0.65,0.55],accent)
        self.rod('arm_draw',(6.1,26.2,0),(5.0,29.6,-3.0),1.45,1.85,metal)
        self.cube('arm_draw',[4.0,29.0,-4.0],[1.9,1.8,1.8],plate,rot=[0,0,9],pivot=[5.0,30.0,-3.5])
        self.rod('arm_draw',(4.8,30.0,-2.6),(-4.9,34.0,-5.4),0.72,0.9,plate)
        self.cube('arm_draw',[-6.1,33.1,-6.7],[1.45,1.55,1.2],gold if royal else silver)
        self.cube('arm_draw',[-6.05,33.7,-7.2],[1.35,0.38,0.36],accent)
        # Slim layered vambrace and small elbow cap instead of a single oversized beam.
        self.cube('arm_draw',[-2.4,32.1,-8.1],[2.0,0.62,0.72],gold if royal else metal,rot=[0,0,18],pivot=[-1.4,32.4,-8.1])
        self.cube('arm_draw',[3.5,29.3,-5.1],[1.4,0.9,0.9],silver,rot=[0,0,9],pivot=[4.2,29.8,-5.1])
        self.cube('arm_bow',[-9.7,24.4,-6.0],[2.0,0.75,0.85],gold if royal else accent,rot=[0,0,-12],pivot=[-8.7,24.8,-6.0])
        # articulated fingers wrap the bow grip rather than float beside it.
        for i in range(3): self.cube('arm_bow',[-12.8+i*0.66,25.4,-9.6],[0.48,0.72,0.42],bone if standard else silver)
        # Helm: open-faced revenant death-mask under a swept mourning cowl.
        # The skull is sculpted from separated angled plates; no single cube forms the face.
        self.cube('helm',[-2.55,33.2,-1.9],[5.1,5.2,4.1],metal)
        self.cube('helm',[-3.15,35.3,1.35],[6.3,3.3,1.05],cloth)
        self.cube('helm',[-2.85,37.3,-1.4],[5.7,1.15,4.0],plate)
        self.cube('helm',[-3.8,34.5,-0.25],[1.35,4.0,3.2],cloth,rot=[0,0,-9],pivot=[-3.1,36.4,-0.25])
        self.cube('helm',[2.45,34.5,-0.25],[1.35,4.0,3.2],cloth,rot=[0,0,9],pivot=[3.1,36.4,-0.25])
        # Brow and recessed eyes. Keep the eye line clear from the crown and arm.
        self.rod('helm',(-2.7,36.0,-4.15),(0,36.8,-4.55),0.72,0.72,plate)
        self.rod('helm',(0,36.8,-4.55),(2.7,36.0,-4.15),0.72,0.72,plate)
        self.cube('helm',[-2.25,35.0,-4.72],[1.55,0.72,0.36],soul,rot=[0,0,-12],pivot=[-1.5,35.35,-4.72])
        self.cube('helm',[0.7,35.0,-4.72],[1.55,0.72,0.36],soul,rot=[0,0,12],pivot=[1.5,35.35,-4.72])
        self.cube('helm',[-0.42,34.0,-4.8],[0.84,1.0,0.42],0)
        # Cheek plates angle inward to a short bone jaw; no long nose or beak.
        self.rod('helm',(-2.65,34.6,-4.2),(-1.55,32.9,-4.9),1.05,0.8,bone)
        self.rod('helm',(2.65,34.6,-4.2),(1.55,32.9,-4.9),1.05,0.8,bone)
        self.cube('helm',[-1.55,32.3,-5.0],[3.1,0.82,0.62],bone)
        for tx in (-1.1,-0.35,0.4,1.15):
            self.cube('helm',[tx-0.13,31.95,-5.28],[0.26,0.42,0.26],silver)
        # One long antler sweeps back; the smaller opposite horn keeps the head asymmetric.
        self.rod('helm',(-2.7,37.3,-0.6),(-5.1,41.3,0.3),0.92,0.98,gold if royal else accent)
        self.rod('helm',(-5.1,41.3,0.3),(-8.1,43.4,1.8),0.62,0.68,bone if standard else accent)
        self.rod('helm',(2.6,37.1,-0.5),(4.3,39.4,0.8),0.68,0.74,gold if royal else accent)
        # Three narrow crest blades rise from the cowl, framing a single soul gem.
        self.rod('helm_crest',(0,38.2,0.3),(0.4,42.5,2.8),0.9,0.9,gold if royal else accent)
        self.rod('helm_crest',(-1.55,38.1,0.4),(-4.1,41.4,2.2),0.72,0.78,gold if royal else plate)
        self.rod('helm_crest',(1.55,38.1,0.4),(3.0,40.7,2.2),0.65,0.72,gold if royal else plate)
        self.cube('helm_crest',[-0.72,39.1,-0.1],[1.44,1.1,1.55],soul if not royal else 14)
        if exalted:
            self.rod('helm_crest',(-0.8,41.0,1.3),(-3.9,45.0,2.8),0.82,0.9,accent)
            self.rod('helm_crest',(0.8,41.0,1.3),(3.7,44.2,2.8),0.78,0.85,accent)
        # Soul reliquary built as an armoured frame around a clearly visible gem.
        self.cube('soul_reliquary',[-2.2,21.6,-7.7],[4.4,4.8,1.2],metal)
        self.cube('soul_reliquary',[-1.75,22.05,-8.35],[3.5,3.9,0.7],gold if royal else plate)
        self.cube('soul_reliquary',[-0.95,22.8,-8.82],[1.9,2.3,0.7],soul)
        self.cube('soul_reliquary',[-0.28,23.65,-9.0],[0.56,0.65,0.3],bone)
        # Cloak and coat tails. Asymmetric, layered and cloth-led rather than a simple cape box.
        self.cube('mantle',[-4.8,18.0,3.0],[9.6,10.8,0.75],cloth)
        self.cube('mantle',[-5.2,23.0,3.25],[10.4,2.2,0.65],plate if royal else cloth)
        for i in range(5):
            xx=-4.2+i*2.1
            self.cube('mantle',[xx,18.2,3.8],[0.42,9.4,0.28],gold if royal else (10 if spectral else 12))
        self.cube('mantle_left_tail',[-7.0,5.0,3.0],[3.6,10.3,1.0],cloth,rot=[0,0,-12],pivot=[-5.2,14,3])
        self.cube('mantle_left_tail',[-7.8,3.6,2.6],[1.1,7.2,0.5],gold if royal else accent,rot=[0,0,-12],pivot=[-5.2,14,3])
        self.cube('mantle_right_tail',[3.4,4.3,3.0],[3.7,11.0,1.0],cloth,rot=[0,0,10],pivot=[5.2,14,3])
        self.cube('mantle_right_tail',[6.2,3.4,2.6],[1.1,7.8,0.5],gold if royal else accent,rot=[0,0,10],pivot=[5.2,14,3])
        self.cube('mantle_left_tail',[-9.2,4.6,4.1],[1.6,9.0,0.45],12,rot=[0,0,-20],pivot=[-8.4,9.0,4.1])
        self.cube('mantle_right_tail',[8.0,3.4,4.1],[1.6,9.6,0.45],12,rot=[0,0,18],pivot=[8.8,8.2,4.1])
        # Bow: continuous recurved stave with visible grip, string, and drawn arrow.
        bowmat=gold if royal else (10 if spectral else (9 if corrupt else 2))
        bowdark=metal if not spectral else 1
        pts=[(-19.0,41.0,-8.0),(-17.2,37.0,-8.0),(-14.7,32.5,-8.0),(-11.6,27.0,-8.0),(-14.7,21.5,-8.0),(-17.2,16.8,-8.0),(-19.0,13.8,-8.0)]
        for i in range(len(pts)-1):
            self.rod('oathbow_stave',pts[i],pts[i+1],2.0 if i not in (2,3) else 3.0,1.8,bowmat if i in (0,1,4,5) else bowdark)
        # Reinforced bow tips and central grip wrapping.
        self.cube('oathbow_stave',[-19.5,40.3,-8.9],[1.7,1.9,2.0],gold if royal else accent,rot=[0,0,-25],pivot=[-18.7,41.0,-8])
        self.cube('oathbow_stave',[-19.5,13.2,-8.9],[1.7,1.9,2.0],gold if royal else accent,rot=[0,0,25],pivot=[-18.7,13.8,-8])
        self.cube('oathbow_stave',[-12.7,25.3,-9.0],[2.4,3.6,2.5],leather)
        self.cube('oathbow_stave',[-12.6,26.2,-10.0],[2.0,1.2,0.65],gold if royal else silver)
        self.cube('oathbow_stave',[-13.2,25.8,-10.5],[0.65,2.0,0.4],soul)
        # Bow limb reinforcements, engraved nocks and the grip's soul ring.
        for yy in (18.0,21.5,32.5,36.5):
            self.cube('oathbow_stave',[-15.0 if yy>27 else -15.1,yy,-9.1],[2.2,0.75,0.3],gold if royal else accent,rot=[0,0,(-8 if yy>27 else 8)],pivot=[-14.0,yy+0.3,-9.1])
        self.cube('oathbow_stave',[-13.3,27.2,-10.2],[2.2,0.6,0.35],soul)
        # string strands, with a controlled deflection where the draw hand pinches it.
        self.rod('bowstring',(-19.0,40.6,-9.2),(-7.3,33.8,-9.5),0.34,0.34,6 if not spectral else 10)
        self.rod('bowstring',(-7.3,33.8,-9.5),(-19.0,14.2,-9.2),0.34,0.34,6 if not spectral else 10)
        self.cube('oathbow_stave',[-12.7,26.1,-10.2],[1.2,2.0,0.25],6 if not spectral else 10)
        # Arrow shaft visibly leaves the drawing hand and points forward, with fletching and a metal head.
        self.cube('drawn_arrow',[-7.2,33.4,-18.5],[0.42,0.42,10.0],gold if royal else (10 if spectral else 7))
        self.cube('drawn_arrow',[-7.58,33.08,-20.1],[1.15,1.0,1.7],silver if not corrupt else 9)
        self.cube('drawn_arrow',[-7.65,33.4,-8.6],[1.1,0.28,2.8],bone)
        self.cube('drawn_arrow',[-7.2,33.0,-8.6],[0.28,1.1,2.8],bone)
        # Small funerary crest on the oversized pauldron: a trophy, not a bone-heavy body.
        self.cube('shoulder_left',[-11.2,26.0,-6.1],[3.1,2.8,1.0],bone)
        self.cube('shoulder_left',[-10.7,27.0,-6.8],[0.7,0.8,0.25],metal)
        self.cube('shoulder_left',[-8.8,27.0,-6.8],[0.7,0.8,0.25],metal)
        self.cube('shoulder_left',[-10.0,25.8,-6.85],[0.8,0.65,0.25],gold if royal else accent)
        self.rod('shoulder_left',(-11.0,28.0,-5.5),(-12.5,31.0,-4.8),0.7,0.8,bone)
        self.rod('shoulder_left',(-8.0,28.0,-5.5),(-7.0,30.0,-4.5),0.65,0.8,bone)
        # A real back quiver with capped metal ends and visible feathered bolts.
        self.cube('quiver_case',[3.7,22.0,4.7],[2.7,12.2,2.0],leather,rot=[0,0,-12],pivot=[5,28,5])
        self.cube('quiver_case',[3.45,22.0,4.0],[3.2,0.85,2.6],gold if royal else plate,rot=[0,0,-12],pivot=[5,22.4,5])
        self.cube('quiver_case',[4.0,33.0,4.2],[2.7,0.9,2.5],gold if royal else plate,rot=[0,0,-12],pivot=[5,33.4,5])
        for i,x in enumerate((3.9,4.8,5.7)):
            self.cube('quiver_fletching',[x,33.0,4.8],[0.55,5.0,0.6],bone if not spectral else 10,rot=[0,0,(i-1)*5],pivot=[x,35.5,4.8])
            self.cube('quiver_fletching',[x,37.0,4.8],[0.9,1.8,0.8],accent)
        # Belt hardware and a pair of small field pouches.
        self.cube('pelvis',[-5.4,14.4,-5.0],[2.4,2.8,1.6],leather)
        self.cube('pelvis',[3.0,14.4,-5.0],[2.4,2.8,1.6],leather)
        self.cube('pelvis',[-0.9,14.4,-5.9],[1.8,1.8,0.55],gold if royal else accent)
        self.rod('pelvis',(-2.1,15.4,-5.9),(0,13.6,-6.0),0.42,0.35,silver)
        self.rod('pelvis',(0,13.6,-6.0),(2.1,15.4,-5.9),0.42,0.35,silver)
        self.cube('pelvis',[-5.5,12.2,-5.0],[2.6,1.2,1.4],plate)
        # Armour detail: only small bone trophies/ribs; plates and cloth remain dominant.
        for y in (19.4,21.6,23.8):
            self.cube('torso_core',[-5.9,y,-5.8],[1.0,0.75,0.35],bone,rot=[0,0,12],pivot=[-5.4,y+0.35,-5.8])
            self.cube('torso_core',[4.9,y,-5.8],[1.0,0.75,0.35],bone,rot=[0,0,-12],pivot=[5.4,y+0.35,-5.8])
        # Form-defining silhouette changes.
        if standard:
            # Funeral hood and long, torn coat define the baseline silhouette.
            self.cube('mantle',[-6.8,21.0,4.05],[13.6,8.0,0.7],12)
            self.cube('mantle_left_tail',[-8.0,4.5,3.7],[2.6,13.8,0.65],cloth,rot=[0,0,-18],pivot=[-6.8,13,3.7])
            self.cube('mantle_right_tail',[5.7,5.0,3.7],[2.4,12.7,0.65],cloth,rot=[0,0,15],pivot=[6.8,13,3.7])
            self.cube('mantle_left_tail',[-10.1,6.0,4.0],[1.1,9.5,0.4],12,rot=[0,0,-24],pivot=[-9.4,11,4.0])
            self.cube('mantle_right_tail',[7.6,5.2,4.0],[1.0,9.0,0.4],12,rot=[0,0,22],pivot=[8.3,10,4.0])
            self.rod('mantle_left_tail',(-6.4,7.4,4.2),(-8.6,2.0,4.2),0.55,0.45,accent)
            self.rod('mantle_right_tail',(6.8,8.1,4.2),(8.8,3.0,4.2),0.5,0.45,accent)
            self.rod('back_sigil',(-5.5,27,5),(-8.1,34,5),1.3,1.0,8)
            self.rod('back_sigil',(5.5,27,5),(8.1,34,5),1.3,1.0,8)
            self.cube('mantle',[-5.1,18.8,4.5],[1.0,7.4,0.45],8)
            self.cube('mantle',[-7.2,25.2,3.95],[3.0,3.4,0.8],0,rot=[0,0,-18],pivot=[-5.7,26.9,3.95])
            self.cube('mantle',[4.4,22.2,4.5],[2.0,5.4,0.6],12,rot=[0,0,8],pivot=[5.4,24.9,4.5])
            self.rod('back_sigil',(-5.5,26.5,5.1),(0,31.0,5.2),0.6,0.5,8)
            self.rod('back_sigil',(0,31.0,5.2),(5.0,26.0,5.1),0.6,0.5,8)
            for x,y in ((-8,20),(8,18),(-6,14),(6,12)):
                self.cube('mantle',[x-0.55,y,4.55],[1.1,2.2,0.6],soul,rot=[0,0,14 if x<0 else -14],pivot=[x,y+1,4.55])
        if spectral:
            # The Spectral Warden is wider and more ethereal, with floating shoulder fins and a soul veil.
            winglen=17 if not exalted else 21
            # Broad spectral wings sweep upward and out, then taper into long trailing shards.
            for bone_name,sgn in [('veil_wing_left',-1),('veil_wing_right',1)]:
                self.rod(bone_name,(sgn*5.0,27,4),(sgn*12.0,36.0,5),2.0,1.1,10)
                self.rod(bone_name,(sgn*12.0,36.0,5),(sgn*19.0,34.0,5),1.6,0.9,6)
                self.rod(bone_name,(sgn*19.0,34.0,5),(sgn*23.0,27.0,5),1.35,0.8,10)
                self.rod(bone_name,(sgn*23.0,27.0,5),(sgn*20.0,17.0,5),1.15,0.8,6)
                self.rod(bone_name,(sgn*12.0,29.0,5),(sgn*17.0,17.0,6),1.0,0.7,10)
                self.rod(bone_name,(sgn*7.0,24.0,5),(sgn*12.0,11.0,6),0.9,0.7,6)
            for x,y in ((-21,28),(-18,22),(-14,16),(21,28),(18,22),(14,16)):
                self.cube('mantle',[x-0.5,y,5.0],[1.0,4.6,0.55],6,rot=[0,0,18 if x<0 else -18],pivot=[x,y+2,5.0])
            self.cube('veil_wing_left',[-20.0,25.0,5.3],[3.5,9.8,0.55],10,rot=[0,0,-20],pivot=[-18.2,30.0,5.3])
            self.cube('veil_wing_left',[-17.0,16.0,5.6],[2.6,8.0,0.45],6,rot=[0,0,-15],pivot=[-15.7,20.0,5.6])
            self.cube('veil_wing_right',[16.5,25.0,5.3],[3.5,9.8,0.55],10,rot=[0,0,20],pivot=[18.2,30.0,5.3])
            self.cube('veil_wing_right',[14.4,16.0,5.6],[2.6,8.0,0.45],6,rot=[0,0,15],pivot=[15.7,20.0,5.6])
            self.cube('mantle',[-7.2,5.4,3.5],[14.4,13.6,0.8],12)
            self.cube('back_sigil',[-0.5,22,5.2],[1.0,9.5,0.65],6)
            self.rod('halo',(-7,41,4),(0,48,4),1.0,0.8,10); self.rod('halo',(0,48,4),(7,41,4),1.0,0.8,10)
            self.cube('helm',[-4.8,30.2,-2.6],[9.6,2.4,5.2],10)
            self.cube('mantle',[-7.7,4.2,4.1],[4.0,8.4,0.6],10,rot=[0,0,-12],pivot=[-5.7,8.3,4.1])
            self.cube('mantle',[3.7,4.2,4.1],[4.0,8.4,0.6],10,rot=[0,0,12],pivot=[5.7,8.3,4.1])
            if exalted:
                for x in (-1,1):
                    self.rod('veil_wing_left' if x<0 else 'veil_wing_right',(x*13,30,5),(x*23,36,5),1.6,1.1,6)
                    self.rod('veil_wing_left' if x<0 else 'veil_wing_right',(x*23,36,5),(x*21,16,5),1.4,1.0,10)
                self.cube('ascension_aura',[-0.6,15,6.0],[1.2,24,0.5],6)
        if royal:
            # Heavier imperial shoulders, vertical banner, layered crest and a framed crown.
            self.cube('shoulder_left',[-11.8,25.5,-1.6],[7.6,5.1,5.8],3,rot=[0,0,-8],pivot=[-8.0,28.0,-1.6])
            self.cube('shoulder_left',[-13.0,28.0,-3.5],[7.0,2.2,2.7],14,rot=[0,0,-8],pivot=[-9.5,29.1,-3.5])
            self.cube('shoulder_left',[-12.1,23.8,-3.2],[5.8,1.3,2.1],3,rot=[0,0,8],pivot=[-9.2,24.4,-3.2])
            self.cube('shoulder_right',[6.2,25.7,-1.8],[5.0,4.5,5.1],3,rot=[0,0,7],pivot=[8.7,28.0,-1.8])
            self.cube('shoulder_right',[6.8,28.0,-3.5],[4.6,2.0,2.6],14)
            self.cube('helm_crest',[-4.8,39.3,-0.5],[9.6,1.8,2.4],3)
            self.cube('helm_crest',[-4.2,40.7,-0.3],[8.4,0.75,1.8],14)
            for x,h in ((-3.5,43.8),(-1.8,45.3),(0,47.0),(1.8,45.3),(3.5,43.8)):
                self.rod('regalia_spire',(x,40.5,0),(x*1.2,h,0.7),1.0,1.25,14)
            self.rod('regalia_spire',(-4.3,41.2,0),(-6.8,44.0,1),1.15,1.25,3)
            self.rod('regalia_spire',(4.3,41.2,0),(6.8,44.0,1),1.15,1.25,3)
            self.cube('torso_core',[-4.2,22.0,-6.0],[8.4,4.8,1.25],3)
            self.cube('torso_core',[-3.6,24.0,-6.8],[7.2,0.8,0.55],14)
            self.cube('royal_banner',[-7.0,17.0,5.0],[14.0,12.5,0.75],12)
            self.cube('royal_banner',[-7.8,27.6,5.2],[15.6,1.4,0.7],3)
            self.cube('royal_banner',[-1.25,25.1,5.8],[2.5,2.5,0.45],14)
            self.cube('royal_banner',[-0.65,25.6,6.25],[1.3,1.3,0.35],6)
            self.cube('royal_banner',[-0.8,14.0,5.8],[1.6,15.0,0.4],14)
            for x in (-6,6):
                self.rod('royal_banner',(x,28,5.2),(x*1.45,18,5.6),0.7,0.55,3)
            if exalted:
                self.rod('regalia_spire',(-5,43,0),( -9,47,1),1.1,1.3,14)
                self.rod('regalia_spire',(5,43,0),(9,47,1),1.1,1.3,14)
                self.cube('ascension_aura',[-0.65,18,6],[1.3,19,0.7],3)
        if corrupt:
            # Asymmetric rift corruption: one overgrown pauldron, broken plating and hooked growths.
            self.cube('shoulder_left',[-11.5,24.5,-2.5],[8.5,7.0,6.8],9,rot=[0,0,-8],pivot=[-7.2,28.0,-2.5])
            self.cube('shoulder_left',[-12.5,26.8,-4.1],[6.5,3.2,2.8],0,rot=[0,0,-13],pivot=[-9.2,28.4,-4.1])
            self.cube('shoulder_left',[-13.0,22.5,-4.5],[5.8,2.0,2.4],9,rot=[0,0,10],pivot=[-10.1,23.5,-4.5])
            self.rod('rift_growth_left',(-12,29,0),(-17,36,0),2.0,2.0,9)
            self.rod('rift_growth_left',(-16,34,0),(-21,35,1),1.5,1.5,9)
            self.rod('rift_growth_left',(-16,31,-0.5),(-20,27,-1),1.3,1.3,9)
            self.cube('shoulder_right',[7.0,26,-2],[3.4,3.7,4.0],0)
            self.rod('rift_growth_right',(8.7,27,0),(11.6,32,0),1.35,1.5,9)
            self.rod('rift_tail',(1.5,10,4),(7,4,7),2.2,1.8,9)
            self.rod('rift_tail',(7,4,7),(12,5,8),1.6,1.4,9)
            self.rod('rift_tail',(9,5,7),(11,1,8),1.3,1.2,9)
            # A warped, elongated right vambrace gives this line a different arm silhouette.
            self.rod('arm_draw',(4.2,27.7,-4.1),(-5.4,31.2,-8.0),2.2,2.25,9)
            self.rod('arm_draw',(9.0,26.0,-2.0),(11.5,21.5,-4.0),2.4,2.4,0)
            self.rod('arm_draw',(11.5,21.5,-4.0),(14.0,19.0,-5.0),1.4,1.4,9)
            self.rod('arm_draw',(11.5,21.5,-4.0),(9.7,17.0,-5.0),1.25,1.25,9)
            self.rod('arm_draw',(11.5,21.5,-4.0),(13.7,23.2,-5.0),1.1,1.1,9)
            # Red fissure channels across the chest and gauntlet.
            self.cube('torso_core',[-2.0,20.0,-7.5],[0.55,8.0,0.32],9,rot=[0,0,17],pivot=[-1.7,24,-7.5])
            self.cube('torso_core',[2.4,20.4,-7.5],[0.5,5.0,0.32],9,rot=[0,0,-13],pivot=[2.6,23,-7.5])
            self.cube('mantle_right_tail',[4.0,2.8,4.3],[4.0,12.5,0.7],9,rot=[0,0,25],pivot=[5.5,10,4.3])
            self.rod('helm_crest',(3.0,40.0,0),(7.5,46.0,1),1.3,1.4,9)
            self.rod('helm_crest',(-2.0,40.0,0),(-5.0,43.0,1),1.1,1.2,9)
            if exalted:
                self.rod('rift_growth_left',(-16,34,0),(-21,43,1),1.8,1.6,9)
                self.rod('rift_growth_right',(11,32,0),(16,41,1),1.6,1.4,9)
                self.cube('ascension_aura',[-1.0,13,6],[2.0,24,0.7],9)
        if exalted:
            # Ascended variants gain a visible crown/halo arc and a larger soul aperture.
            self.cube('soul_reliquary',[-2.8,21.0,-8.1],[5.6,5.8,1.1],gold if royal else (9 if corrupt else (10 if spectral else 8)))
            self.cube('soul_reliquary',[-1.15,22.4,-9.0],[2.3,3.0,0.8],soul)
            self.rod('ascension_aura',(-7,35,6),(0,43,6),0.85,0.75,accent)
            self.rod('ascension_aura',(0,43,6),(7,35,6),0.85,0.75,accent)
        # Collar, chain, rivets and etched armour bands give the plates a crafted finish.
        self.cube('torso_core',[-4.6,28.7,-3.7],[9.2,1.8,4.6],metal)
        self.cube('torso_core',[-3.8,29.5,-4.6],[7.6,0.75,2.2],gold if royal else accent)
        for i in range(6):
            xx=-4.4+i*1.75
            self.cube('torso_core',[xx,18.0,-5.4],[0.72,0.7,0.35],gold if royal else silver)
        for i in range(5):
            yy=18.5+i*1.8
            self.cube('mantle',[5.65,yy,4.1],[0.45,0.9,0.35],gold if royal else accent)
        # Small fasteners and edge bands, kept intentionally sparse at distance.
        for x in (-4.8,4.8):
            self.cube('torso_core',[x-0.45,27.5,-6.2],[0.9,0.9,0.5],gold if royal else silver)
        # Metadata for render scale; all geometry has a full independent body and no legacy body bones.
        return {
          'description':{'identifier':self.identifier,'texture_width':256,'texture_height':256,'visible_bounds_width':5.8 if spectral or corrupt else 5.2,'visible_bounds_height':5.8,'visible_bounds_offset':[0,1.4,0]},
          'bones':self.bones
        }

FORMS=[
 ('standard','standard','geometry.gravebound.bone_archer_evolution_standard'),
 ('spectral','ascendant','geometry.gravebound.bone_archer_evolution_spectral_ascendant'),
 ('royal','ascendant','geometry.gravebound.bone_archer_evolution_royal_ascendant'),
 ('corrupted','ascendant','geometry.gravebound.bone_archer_evolution_corrupted_ascendant'),
 ('spectral','exalted','geometry.gravebound.bone_archer_evolution_spectral_exalted'),
 ('royal','exalted','geometry.gravebound.bone_archer_evolution_royal_exalted'),
 ('corrupted','exalted','geometry.gravebound.bone_archer_evolution_corrupted_exalted'),
]

# Generate textures for all visual identities.
TEX_DIR.mkdir(parents=True,exist_ok=True)
for style in PALETTES: make_atlas(style,TEX_DIR/f'{style}.png')

# Standard non-evolved model and seven dedicated evolutionary geometry slots.
base=Model('standard','standard','geometry.gravebound.bone_archer').build()
# Keep base and evolution-standard geometrically consistent but with distinct identifier.
evo=[]
for style,stage,ident in FORMS:
    evo.append(Model(style,stage,ident).build())
(GEO_DIR/'bone_archer.geo.json').write_text(json.dumps({'format_version':'1.12.0','minecraft:geometry':[base]},indent=2)+'\n')
(GEO_DIR/'bone_archer_evolution.geo.json').write_text(json.dumps({'format_version':'1.12.0','minecraft:geometry':evo},indent=2)+'\n')

# Rebuild all Bone Archer animations against the new rig, retaining the same aliases in the client entity.
anim_path=RP/'animations'/'gravebound.animation.json'
data=json.loads(anim_path.read_text())
anims=data['animations']
def keyframes(times, values): return {str(t):v for t,v in zip(times,values)}
anims['animation.gravebound.bone_archer.idle']={
 'loop':True,'animation_length':3.0,'bones':{
  'torso_core':{'rotation':keyframes([0,1.5,3],[[0,0,0],[0,1.2,0],[0,0,0]]),'position':keyframes([0,1.5,3],[[0,0,0],[0,0.18,0],[0,0,0]])},
  'helm':{'rotation':keyframes([0,1.5,3],[[0,0,0],[0,-1.2,0],[0,0,0]])},
  'mantle_left_tail':{'rotation':keyframes([0,1.5,3],[[0,0,0],[0,0,-2.5],[0,0,0]])},
  'mantle_right_tail':{'rotation':keyframes([0,1.5,3],[[0,0,0],[0,0,2.5],[0,0,0]])},
  'soul_reliquary':{'rotation':keyframes([0,1.5,3],[[0,0,0],[0,8,0],[0,0,0]])},
  'spine_lattice':{'rotation':keyframes([0,1.5,3],[[0,0,0],[0,1.5,0],[0,0,0]]),'position':keyframes([0,1.5,3],[[0,0,0],[0,0.18,0],[0,0,0]])},
  'beak_mask':{'rotation':keyframes([0,1.5,3],[[0,0,0],[0,2,0],[0,0,0]])},
  'bow_frame':{'rotation':keyframes([0,1.5,3],[[0,0,0],[0,0,2],[0,0,0]])},
  'shoulder_quill':{'rotation':keyframes([0,1.5,3],[[0,0,0],[0,0,-2],[0,0,0]])}
 }}
anims['animation.gravebound.bone_archer.move']={
 'loop':True,'animation_length':1.0,'bones':{
  'leg_left':{'rotation':keyframes([0,0.5,1],[[24,0,0],[-24,0,0],[24,0,0]])},
  'leg_right':{'rotation':keyframes([0,0.5,1],[[-24,0,0],[24,0,0],[-24,0,0]])},
  'torso_core':{'position':keyframes([0,0.5,1],[[0,0,0],[0,0.55,0],[0,0,0]])},
  'mantle_left_tail':{'rotation':keyframes([0,0.5,1],[[0,0,-6],[0,0,5],[0,0,-6]])},
  'mantle_right_tail':{'rotation':keyframes([0,0.5,1],[[0,0,6],[0,0,-5],[0,0,6]])},
  'stilt_leg_left':{'rotation':keyframes([0,0.5,1],[[32,0,15],[-32,0,15],[32,0,15]])},
  'stilt_leg_right':{'rotation':keyframes([0,0.5,1],[[-32,0,-15],[32,0,-15],[-32,0,-15]])},
  'spine_lattice':{'position':keyframes([0,0.5,1],[[0,0,0],[0,0.5,0],[0,0,0]])},
  'bow_frame':{'rotation':keyframes([0,0.5,1],[[0,0,-3],[0,0,3],[0,0,-3]])},
  'shoulder_quill':{'rotation':keyframes([0,0.5,1],[[0,0,-4],[0,0,4],[0,0,-4]])},
  'hook_arm':{'rotation':keyframes([0,0.5,1],[[0,0,0],[12,0,0],[0,0,0]])},
  'draw_arm':{'rotation':keyframes([0,0.5,1],[[0,0,0],[-12,0,0],[0,0,0]])}
 }}
anims['animation.gravebound.bone_archer.attack']={
 'loop':False,'animation_length':0.85,'bones':{
  'arm_draw':{'rotation':keyframes([0,0.18,0.42,0.62,0.85],[[0,0,0],[-5,0,0],[-18,0,0],[7,0,0],[0,0,0]])},
  'bowstring':{'position':keyframes([0,0.18,0.42,0.62,0.85],[[0,0,0],[0,0,-0.15],[0,0,-1.0],[0,0,0.45],[0,0,0]])},
  'torso_core':{'rotation':keyframes([0,0.18,0.42,0.62,0.85],[[0,0,0],[0,-2,0],[0,5,0],[0,-2,0],[0,0,0]])},
  'oathbow_stave':{'rotation':keyframes([0,0.18,0.42,0.62,0.85],[[0,0,0],[0,0,-1],[0,0,2],[0,0,-1],[0,0,0]])},
  'draw_arm':{'rotation':keyframes([0,0.18,0.42,0.62,0.85],[[0,0,0],[-8,0,0],[-22,0,0],[8,0,0],[0,0,0]])},
  'hook_arm':{'rotation':keyframes([0,0.18,0.42,0.62,0.85],[[0,0,0],[0,0,-8],[0,0,-22],[0,0,6],[0,0,0]])},
  'bow_frame':{'rotation':keyframes([0,0.18,0.42,0.62,0.85],[[0,0,0],[0,0,-2],[0,0,5],[0,0,-2],[0,0,0]])},
  'beak_mask':{'rotation':keyframes([0,0.18,0.42,0.62,0.85],[[0,0,0],[4,0,0],[10,0,0],[-2,0,0],[0,0,0]])}
 }}
anims['animation.gravebound.bone_archer.hurt']={
 'loop':False,'animation_length':0.5,'bones':{
  'torso_core':{'rotation':keyframes([0,0.08,0.22,0.5],[[0,0,0],[0,-7,0],[8,0,0],[0,0,0]]),'position':keyframes([0,0.12,0.28,0.5],[[0,0,0],[0,-0.2,0],[0,0.08,0],[0,0,0]])},
  'helm':{'rotation':keyframes([0,0.08,0.22,0.5],[[0,0,0],[8,0,0],[-4,0,0],[0,0,0]])},
  'arm_bow':{'rotation':keyframes([0,0.08,0.22,0.5],[[0,0,0],[-7,0,5],[4,0,-3],[0,0,0]])},
  'arm_draw':{'rotation':keyframes([0,0.08,0.22,0.5],[[0,0,0],[7,0,-5],[-4,0,3],[0,0,0]])},
  'spine_lattice':{'rotation':keyframes([0,0.08,0.22,0.5],[[0,0,0],[0,-8,6],[8,0,-4],[0,0,0]])},
  'beak_mask':{'rotation':keyframes([0,0.08,0.22,0.5],[[0,0,0],[8,0,0],[-4,0,0],[0,0,0]])},
  'shoulder_quill':{'rotation':keyframes([0,0.08,0.22,0.5],[[0,0,0],[0,0,-8],[0,0,4],[0,0,0]])},
  'hook_arm':{'rotation':keyframes([0,0.08,0.22,0.5],[[0,0,0],[6,0,8],[-4,0,-3],[0,0,0]])}
 }}
anim_path.write_text(json.dumps(data,indent=2)+'\n')

# Keep resource/behavior description accurate for the new visual line.
for mp in (RP/'manifest.json',):
    d=json.loads(mp.read_text()); d['header']['description']='Sixteen distinctive undead with independent rank/doctrine and personal evolution. Bone Archer redesigned as an armoured revenant marksman: Standard, Spectral, Royal and Corrupted forms with Ascendant and Exalted silhouette changes.'
    mp.write_text(json.dumps(d,indent=2)+'\n')

print('Created fresh Bone Archer model line:')
for g in [base]+evo:
    cubes=sum(len(b.get('cubes',[])) for b in g['bones'])
    print(g['description']['identifier'], 'bones=',len(g['bones']),'cubes=',cubes,'names=',','.join(b['name'] for b in g['bones']))

# Rank meshes are built as structured upgrades of the armoured Standard rig.
def build_rank_geometry(rank, doctrine=None, identifier=None):
    suffix = ('_' + doctrine) if doctrine else ''
    ident = identifier or f'geometry.gravebound.bone_archer_{rank}{suffix}'
    model = Model('standard', 'standard', ident)
    geometry = model.build()
    def b(name, pivot, parent='root'): model.bone(name, pivot, parent)
    def c(bone, origin, size, mat, rot=None, pivot=None): model.cube(bone, origin, size, mat, rot=rot, pivot=pivot)
    def r(bone, a, z, width, depth, mat): model.rod(bone, a, z, width, depth, mat)
    if rank == 'elite':
        b('elite_crest',(0,41,0),'helm_crest')
        c('elite_crest',[-1.2,39.5,-0.8],[2.4,4.2,1.8],2)
        c('elite_crest',[-4.2,40.2,-0.4],[1.2,2.4,1.3],8)
        c('elite_crest',[3,40.2,-0.4],[1.2,2.4,1.3],8)
        b('elite_pauldron',(-7.2,27,0),'shoulder_left')
        c('elite_pauldron',[-12,24.5,-3.8],[8,5.5,7.3],1)
        c('elite_pauldron',[-12.5,27.2,-4.4],[7,1,7.8],2)
        c('elite_pauldron',[-10.1,23.2,-4.9],[4.2,1.1,0.8],8)
        b('elite_bracer',(6,26,0),'arm_draw')
        c('elite_bracer',[5.5,20.5,-5.6],[3.4,6.2,2.5],1)
        c('elite_bracer',[5.3,22.6,-6],[3.8,1,0.8],8)
        b('elite_quiver_cap',(5,34,5),'quiver_case')
        c('elite_quiver_cap',[4.2,32.7,4.5],[2.4,1.4,1.1],3)
        geometry['description']['visible_bounds_width'] = 5.4
    elif rank == 'champion':
        b('champion_crown',(0,41,0),'helm_crest')
        c('champion_crown',[-1.5,39,-1],[3,6,2],2)
        c('champion_crown',[-5,40,-0.5],[1.4,4,1.3],8)
        c('champion_crown',[3.6,40,-0.5],[1.4,4,1.3],8)
        r('champion_crown',(-4.5,42,0),(-8,45,0),0.75,0.8,3)
        r('champion_crown',(4.5,42,0),(8,45,0),0.75,0.8,3)
        b('champion_left_pauldron',(-7.2,27,0),'shoulder_left')
        c('champion_left_pauldron',[-13.5,24,-3.5],[8.5,6.5,7.4],1)
        c('champion_left_pauldron',[-14.5,27.5,-4.1],[7.4,1.1,8],2)
        c('champion_left_pauldron',[-12.2,23,-4.8],[4.8,1,0.8],8)
        b('champion_right_pauldron',(7.2,27,0),'shoulder_right')
        c('champion_right_pauldron',[5.1,25,-3.4],[5.8,4.6,6.2],1)
        c('champion_right_pauldron',[5.4,28.3,-4],[5.2,0.9,6.8],2)
        b('champion_chest_crest',(0,24,-6),'torso_core')
        c('champion_chest_crest',[-2.4,22,-7.4],[4.8,5,0.9],2)
        c('champion_chest_crest',[-1.2,23,-8],[2.4,3,0.7],6)
        b('champion_mantle_spurs',(0,20,4),'mantle')
        c('champion_mantle_spurs',[-8,17,4],[2,12,1],2)
        c('champion_mantle_spurs',[6,17,4],[2,12,1],2)
        b('champion_bow_reinforcement',(-12,27,-8),'oathbow_stave')
        c('champion_bow_reinforcement',[-20,34,-9],[2.8,5,2.4],1)
        c('champion_bow_reinforcement',[-20,17,-9],[2.8,5,2.4],1)
        geometry['description']['visible_bounds_width'] = 5.8
    elif rank == 'legendary':
        b('legendary_war_crown',(0,42,0),'helm_crest')
        c('legendary_war_crown',[-1.8,39,-1.2],[3.6,8,2.4],2)
        c('legendary_war_crown',[-5.2,40,-0.5],[1.5,5,1.4],8)
        c('legendary_war_crown',[3.7,40,-0.5],[1.5,5,1.4],8)
        r('legendary_war_crown',(-4.5,43,0),(-10,49,0),0.9,0.9,3)
        r('legendary_war_crown',(4.5,43,0),(10,49,0),0.9,0.9,3)
        b('legendary_left_pauldron',(-7.2,27,0),'shoulder_left')
        c('legendary_left_pauldron',[-14.2,23.5,-3.8],[9.2,7.2,7.8],1)
        c('legendary_left_pauldron',[-15.2,27.5,-4.3],[8,1.2,8.4],2)
        c('legendary_left_pauldron',[-12.5,22.4,-5],[5.2,1,0.8],3)
        b('legendary_right_pauldron',(7.2,27,0),'shoulder_right')
        c('legendary_right_pauldron',[5,24.5,-3.5],[6.8,5.3,6.8],1)
        c('legendary_right_pauldron',[5.5,28.5,-4.1],[5.8,1.1,7.4],2)
        b('legendary_cuirass',(0,24,-6),'torso_core')
        c('legendary_cuirass',[-4.6,20.5,-7.2],[9.2,7.8,1],1)
        c('legendary_cuirass',[-3.2,22,-8],[6.4,4.4,0.7],2)
        c('legendary_cuirass',[-1.4,23,-8.6],[2.8,2.8,0.5],6)
        b('legendary_mantle_guards',(0,17,4),'mantle')
        c('legendary_mantle_guards',[-8.5,5,4.2],[2.5,15,1],1)
        c('legendary_mantle_guards',[6,5,4.2],[2.5,15,1],1)
        c('legendary_mantle_guards',[-8.7,5,5],[0.8,14,0.5],2)
        c('legendary_mantle_guards',[7,5,5],[0.8,14,0.5],2)
        b('legendary_bow_runes',(-12,27,-8),'oathbow_stave')
        for y in (18,22,32,36): c('legendary_bow_runes',[-15.3,y,-9.5],[2.8,1,0.5],6)
        b('legendary_quiver_guard',(5,34,5),'quiver_case')
        c('legendary_quiver_guard',[3.8,31.2,4.2],[3.6,2,1.3],3)
        geometry['description']['visible_bounds_width'] = 6.0
        geometry['description']['visible_bounds_height'] = 6.1
    if doctrine == 'soul_sniper':
        b('soul_sniper_scope',(-18,33,-10),'oathbow_stave')
        c('soul_sniper_scope',[-21.2,32.5,-10.6],[5.2,1.8,2.4],1)
        c('soul_sniper_scope',[-22.2,31.8,-11.2],[1.4,3.2,3.2],2)
        c('soul_sniper_scope',[-22.5,32.2,-12],[0.7,2.4,2.4],6)
        b('soul_sniper_stock',(6,25,-5),'arm_draw')
        c('soul_sniper_stock',[6.2,23,-5.4],[5,2.5,2],1)
        c('soul_sniper_stock',[8,23.4,-5.9],[1,1.7,0.5],8)
    elif doctrine == 'bone_ballista':
        b('bone_ballista_yoke',(-12,27,-8),'oathbow_stave')
        c('bone_ballista_yoke',[-23,26,-9],[13,2,2.3],1)
        c('bone_ballista_yoke',[-21,23.5,-8.8],[2,7,2],2)
        c('bone_ballista_yoke',[-11,23.5,-8.8],[2,7,2],2)
        c('bone_ballista_yoke',[-21,29,-9.2],[12,1.2,1],3)
        c('bone_ballista_yoke',[-18,26.2,-10.4],[6,1,0.6],6)
    return geometry

RANK_GEOMETRIES = (
 ('bone_archer_elite.geo.json','elite',None,'geometry.gravebound.bone_archer_elite'),
 ('bone_archer_champion.geo.json','champion',None,'geometry.gravebound.bone_archer_champion'),
 ('bone_archer_legendary.geo.json','legendary',None,'geometry.gravebound.bone_archer_legendary'),
 ('bone_archer_champion_soul_sniper.geo.json','champion','soul_sniper','geometry.gravebound.bone_archer_champion_soul_sniper'),
 ('bone_archer_legendary_soul_sniper.geo.json','legendary','soul_sniper','geometry.gravebound.bone_archer_legendary_soul_sniper'),
 ('bone_archer_champion_bone_ballista.geo.json','champion','bone_ballista','geometry.gravebound.bone_archer_champion_bone_ballista'),
 ('bone_archer_legendary_bone_ballista.geo.json','legendary','bone_ballista','geometry.gravebound.bone_archer_legendary_bone_ballista'),
)
for filename, rank, doctrine, ident in RANK_GEOMETRIES:
    built = build_rank_geometry(rank, doctrine, ident)
    (GEO_DIR / filename).write_text(json.dumps({'format_version':'1.12.0','minecraft:geometry':[built]},indent=2)+'\n')

entity_path = RP / 'entity' / 'bone_archer.entity.json'
entity_data = json.loads(entity_path.read_text(encoding='utf-8'))
entity_desc = entity_data['minecraft:client_entity']['description']
for key in ('default','elite','champion','legendary','standard_model','evolution_standard'):
    entity_desc['textures'][key] = 'textures/entity/bone_archer_forms/standard'
entity_path.write_text(json.dumps(entity_data,indent=2)+'\n')

animation_path = RP / 'animations' / 'gravebound.animation.json'
animation_data = json.loads(animation_path.read_text(encoding='utf-8'))
anims = animation_data['animations']
kf = keyframes
anims['animation.gravebound.bone_archer.idle'] = {
 'loop':True,'animation_length':3.0,'bones':{
  'torso_core':{'rotation':kf([0,1.5,3],[[0,0,0],[0,1.2,0],[0,0,0]]),'position':kf([0,1.5,3],[[0,0,0],[0,0.18,0],[0,0,0]])},
  'helm':{'rotation':kf([0,1.5,3],[[0,0,0],[0,-1.2,0],[0,0,0]])},
  'mantle_left_tail':{'rotation':kf([0,1.5,3],[[0,0,0],[0,0,-2.5],[0,0,0]])},
  'mantle_right_tail':{'rotation':kf([0,1.5,3],[[0,0,0],[0,0,2.5],[0,0,0]])},
  'soul_reliquary':{'rotation':kf([0,1.5,3],[[0,0,0],[0,8,0],[0,0,0]])},
  'quiver_fletching':{'rotation':kf([0,1.5,3],[[0,0,0],[0,0,1.5],[0,0,0]])}
 }}
anims['animation.gravebound.bone_archer.move'] = {
 'loop':True,'animation_length':1.0,'bones':{
  'leg_left':{'rotation':kf([0,0.5,1],[[24,0,0],[-24,0,0],[24,0,0]])},
  'leg_right':{'rotation':kf([0,0.5,1],[[-24,0,0],[24,0,0],[-24,0,0]])},
  'torso_core':{'position':kf([0,0.5,1],[[0,0,0],[0,0.55,0],[0,0,0]])},
  'mantle_left_tail':{'rotation':kf([0,0.5,1],[[0,0,-6],[0,0,5],[0,0,-6]])},
  'mantle_right_tail':{'rotation':kf([0,0.5,1],[[0,0,6],[0,0,-5],[0,0,6]])},
  'arm_bow':{'rotation':kf([0,0.5,1],[[0,0,0],[-3,0,2],[0,0,0]])}
 }}
anims['animation.gravebound.bone_archer.attack'] = {
 'loop':False,'animation_length':0.85,'bones':{
  'arm_draw':{'rotation':kf([0,0.18,0.42,0.62,0.85],[[0,0,0],[-5,0,0],[-18,0,0],[7,0,0],[0,0,0]])},
  'bowstring':{'position':kf([0,0.18,0.42,0.62,0.85],[[0,0,0],[0,0,-0.15],[0,0,-1.0],[0,0,0.45],[0,0,0]])},
  'torso_core':{'rotation':kf([0,0.18,0.42,0.62,0.85],[[0,0,0],[0,-2,0],[0,5,0],[0,-2,0],[0,0,0]])},
  'oathbow_stave':{'rotation':kf([0,0.18,0.42,0.62,0.85],[[0,0,0],[0,0,-1],[0,0,2],[0,0,-1],[0,0,0]])}
 }}
anims['animation.gravebound.bone_archer.hurt'] = {
 'loop':False,'animation_length':0.5,'bones':{
  'torso_core':{'rotation':kf([0,0.08,0.22,0.5],[[0,0,0],[0,-7,0],[8,0,0],[0,0,0]]),'position':kf([0,0.12,0.28,0.5],[[0,0,0],[0,-0.2,0],[0,0.08,0],[0,0,0]])},
  'helm':{'rotation':kf([0,0.08,0.22,0.5],[[0,0,0],[8,0,0],[-4,0,0],[0,0,0]])},
  'arm_bow':{'rotation':kf([0,0.08,0.22,0.5],[[0,0,0],[-7,0,5],[4,0,-3],[0,0,0]])},
  'arm_draw':{'rotation':kf([0,0.08,0.22,0.5],[[0,0,0],[7,0,-5],[-4,0,3],[0,0,0]])}
 }}
animation_path.write_text(json.dumps(animation_data,indent=2)+'\n')
