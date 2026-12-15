from pathlib import Path
import json, math, random, copy
from PIL import Image, ImageDraw

ROOT=Path('/mnt/data/gravebound/current')
RP=ROOT/'src'/'RP'
MODELS=RP/'models'/'entity'
TEX=RP/'textures'/'entity'/'bone_archer_forms'
TEX.mkdir(parents=True,exist_ok=True)

# 16 material tiles in a 4x4 atlas. UV coordinates use 64x64 tiles.
MATERIALS={
 'bone':0,'bone_light':1,'iron':2,'black':3,
 'cloth':4,'leather':5,'gold':6,'gold_light':7,
 'cyan':8,'cyan_dark':9,'red':10,'corrupt':11,
 'wood':12,'purple':13,'silver':14,'shadow':15,
}
PALETTES={
 'standard':{
  'bone':(190,188,174),'bone_light':(226,220,201),'iron':(83,88,99),'black':(29,31,39),
  'cloth':(49,39,53),'leather':(91,64,47),'gold':(126,91,50),'gold_light':(202,161,91),
  'cyan':(97,206,201),'cyan_dark':(33,94,104),'red':(142,54,51),'corrupt':(52,39,45),
  'wood':(95,59,39),'purple':(103,64,126),'silver':(150,154,159),'shadow':(17,20,28)},
 'spectral':{
  'bone':(153,222,231),'bone_light':(221,250,255),'iron':(44,120,150),'black':(12,34,54),
  'cloth':(30,78,108),'leather':(46,91,116),'gold':(60,144,171),'gold_light':(139,237,246),
  'cyan':(79,235,255),'cyan_dark':(25,116,155),'red':(79,129,159),'corrupt':(15,57,78),
  'wood':(34,102,130),'purple':(61,126,170),'silver':(160,221,233),'shadow':(9,26,45)},
 'royal':{
  'bone':(209,199,170),'bone_light':(241,226,183),'iron':(66,62,64),'black':(27,24,29),
  'cloth':(46,24,54),'leather':(92,52,38),'gold':(174,125,42),'gold_light':(242,202,96),
  'cyan':(153,99,190),'cyan_dark':(74,39,105),'red':(139,54,56),'corrupt':(51,31,49),
  'wood':(87,48,27),'purple':(108,54,137),'silver':(176,164,136),'shadow':(18,16,24)},
 'corrupted':{
  'bone':(119,111,111),'bone_light':(173,148,145),'iron':(57,48,56),'black':(19,16,24),
  'cloth':(38,22,33),'leather':(69,39,40),'gold':(104,51,53),'gold_light':(175,73,78),
  'cyan':(171,39,64),'cyan_dark':(84,20,38),'red':(222,47,64),'corrupt':(44,15,29),
  'wood':(61,31,32),'purple':(100,34,68),'silver':(106,91,96),'shadow':(12,9,16)},
}

def make_atlas(style):
    base=PALETTES[style]
    im=Image.new('RGBA',(256,256),(0,0,0,0)); d=ImageDraw.Draw(im)
    rng=random.Random(9081+list(PALETTES).index(style)*31)
    for name,idx in MATERIALS.items():
        x=(idx%4)*64; y=(idx//4)*64
        c=base[name]
        # Distinct pixel-weathered material swatches: shaded edges, mottling and scratches.
        for py in range(64):
            for px in range(64):
                edge=min(px,py,63-px,63-py)
                v=rng.randint(-15,15)
                shade=0.72 if edge<2 else (0.86 if edge<5 else 1.0)
                # Repeating low-contrast block texture with directional scoring.
                if (px//4+py//4)%7==0: v-=8
                if py%13==0 and 4<px<59: v+=8
                rgb=tuple(max(0,min(255,int((ch+v)*shade))) for ch in c)
                im.putpixel((x+px,y+py),(*rgb,255))
        # Material-specific inlaid marks / seams.
        if name in ('gold','gold_light','cyan','red','purple'):
            d.line((x+6,y+8,x+57,y+8),fill=(*tuple(min(255,int(v*1.18)) for v in c),255),width=2)
            d.line((x+8,y+55,x+55,y+55),fill=(*tuple(int(v*.62) for v in c),255),width=2)
        elif name in ('bone','bone_light','iron','silver'):
            for k in range(5):
                xx=x+8+k*11; yy=y+15+(k%2)*5
                d.line((xx,yy,xx+5,yy+18),fill=(*tuple(min(255,int(v*1.12)) for v in c),255),width=1)
        elif name in ('cloth','leather','corrupt'):
            for k in range(6):
                yy=y+8+k*9
                d.line((x+6,yy,x+58,yy),fill=(*tuple(int(v*.75) for v in c),255),width=1)
    im.save(TEX/f'{style}.png')

# Bone/armour geometry builder. Each cube gets a material-specific atlas tile.
class Form:
    def __init__(self, identifier, style, stage='ascendant'):
        self.identifier=identifier; self.style=style; self.stage=stage
        self.bones=[]; self.by={}
        self.add_bone('root',[0,0,0])
        self.add_bone('spine_lattice',[0,18,0],'root')
        self.add_bone('beak_mask',[0,31,-1],'spine_lattice')
        self.add_bone('draw_arm',[6,24,0],'spine_lattice')
        self.add_bone('hook_arm',[-6,24,0],'spine_lattice')
        self.add_bone('stilt_leg_left',[3,10,0],'root')
        self.add_bone('stilt_leg_right',[-3,10,0],'root')
        # The bow is a separate root-level weapon mesh so its global model-space geometry
        # remains correctly placed and does not inherit arm-pivot translation.
        self.add_bone('bow_frame',[0,0,0],'root')
        self.add_bone('shoulder_quill',[0,26,0],'spine_lattice')
    def add_bone(self,name,pivot,parent=None,rotation=None):
        b={'name':name,'pivot':pivot,'cubes':[]}
        if parent: b['parent']=parent
        if rotation: b['rotation']=rotation
        self.bones.append(b); self.by[name]=b
    def cube(self,bone,origin,size,mat,rotation=None,inflate=None):
        idx=MATERIALS[mat]; uv=[(idx%4)*64+3,(idx//4)*64+3]
        c={'origin':list(origin),'size':list(size),'uv':uv}
        if rotation: c['rotation']=list(rotation); c['pivot']=[origin[0]+size[0]/2,origin[1]+size[1]/2,origin[2]+size[2]/2]
        if inflate is not None: c['inflate']=inflate
        self.by[bone]['cubes'].append(c)
    def extra(self,name,pivot,parent,rotation=None): self.add_bone(name,pivot,parent,rotation)
    def build(self):
        # Only retain bones carrying animation names plus bones added for this specific archetype.
        return {'description':{'identifier':self.identifier,'texture_width':256,'texture_height':256,
          'visible_bounds_width':4.1,'visible_bounds_height':4.65,'visible_bounds_offset':[0,1.0,0]},'bones':self.bones}

# Shared helper: archer weapon assembly; bow profile and quiver differ by style.
def add_bow(f,material='wood',accent='gold',width=1,flare=0,style='standard'):
    # A connected recurved bow with a bracing hand, visible string and nocked arrow.
    # The stave is assembled from overlapping blocks so the silhouette reads at game distance.
    bx=11+flare
    # Existing Bone Archer attack/idle animations rotate bow_frame; pivot around its grip, not world origin.
    f.by['bow_frame']['pivot']=[bx+3,20,-12]
    hand_mat={'standard':'bone','spectral':'bone_light','royal':'bone_light','corrupted':'bone'}[style]
    # Extend the draw arm to meet the grip; this prevents a detached weapon silhouette.
    f.cube('draw_arm',[7,17,-7],[7,5,5],hand_mat)
    f.cube('draw_arm',[11,17,-11],[5,5,4],hand_mat)
    # Lower tip -> lower limb -> grip -> upper limb -> upper tip; sections intentionally overlap.
    f.cube('bow_frame',[bx+9,0,-12],[3,8,3],material)
    f.cube('bow_frame',[bx+5,6,-12],[4,12,3],material)
    f.cube('bow_frame',[bx,15,-13],[5,9,4],accent)
    f.cube('bow_frame',[bx+5,21,-12],[4,12,3],material)
    f.cube('bow_frame',[bx+9,31,-12],[3,8,3],material)
    # String, handguard and glowing/ornate centre plate.
    f.cube('bow_frame',[bx-1,4,-9],[1,31,1],accent)
    f.cube('bow_frame',[bx-1,17,-14],[7,3,2],hand_mat)
    f.cube('bow_frame',[bx+1,16,-15],[3,7,2],accent)
    # Each evolution has a different weapon signature, not just a texture change.
    if style=='spectral':
        f.cube('bow_frame',[bx+6,2,-14],[2,7,3],'bone_light')
        f.cube('bow_frame',[bx+6,30,-14],[2,8,3],'bone_light')
        f.cube('bow_frame',[bx+1,18,-16],[3,4,2],'cyan')
    elif style=='royal':
        f.cube('bow_frame',[bx+7,1,-14],[4,5,3],'gold_light')
        f.cube('bow_frame',[bx+7,33,-14],[4,5,3],'gold_light')
        f.cube('bow_frame',[bx-1,17,-16],[7,3,2],'purple')
    elif style=='corrupted':
        f.cube('bow_frame',[bx+7,1,-14],[3,8,3],'red')
        f.cube('bow_frame',[bx+7,29,-14],[3,10,3],'red')
        f.cube('bow_frame',[bx+1,17,-16],[5,4,3],'red')

def add_base_archer(f,variant='standard',stage='ascendant'):
    # Full redesign: reinforced torso, hooded skull, actual layered legs and a recognisable archer loadout.
    f.extra('back_mantle',[0,22,3],'spine_lattice')
    f.extra('hood_shell',[0,31,0],'beak_mask')
    f.extra('quiver',[0,24,4],'shoulder_quill')
    f.extra('waist_tasset',[0,12,0],'spine_lattice')
    if variant=='standard':
        # torso: layered cuirass over a ribbed undead frame
        f.cube('spine_lattice',[-5,13,-3],[10,13,6],'black')
        f.cube('spine_lattice',[-4,15,-4],[8,9,2],'bone')
        for y in (16,19,22):
            f.cube('spine_lattice',[-4,y,-5],[8,1,2],'iron')
        f.cube('spine_lattice',[-6,12,-4],[12,2,8],'leather')
        f.cube('spine_lattice',[-4,10,-3],[8,3,6],'black')
        f.cube('spine_lattice',[-2,14,-6],[4,4,2],'purple')
        f.cube('spine_lattice',[-1,15,-7],[2,2,1],'cyan')
        f.cube('spine_lattice',[-3,14,-7],[1,8,1],'bone_light')
        f.cube('spine_lattice',[2,14,-7],[1,8,1],'bone_light')
        f.cube('spine_lattice',[-6,24,-4],[12,3,3],'iron')
        f.cube('spine_lattice',[-7,22,-5],[4,3,2],'bone')
        f.cube('spine_lattice',[3,22,-5],[4,3,2],'bone')
        # asymmetrical shoulder armour / dark half-cloak
        f.cube('spine_lattice',[-9,23,-2],[6,5,6],'iron',rotation=[0,0,-12])
        f.cube('spine_lattice',[4,23,-2],[6,4,5],'black',rotation=[0,0,10])
        f.cube('back_mantle',[-6,14,3],[12,15,2],'cloth')
        f.cube('back_mantle',[-5,7,4],[10,9,2],'cloth',rotation=[4,0,0])
        f.cube('back_mantle',[-7,8,5],[3,9,2],'leather',rotation=[0,0,-8])
        f.cube('back_mantle',[4,6,5],[3,11,2],'leather',rotation=[0,0,8])
        # Skull under an angular hood; forward face is negative Z.
        f.cube('beak_mask',[-3,28,-4],[6,8,6],'bone')
        f.cube('hood_shell',[-5,29,-3],[10,10,7],'black')
        f.cube('hood_shell',[-4,36,-2],[8,2,6],'iron')
        f.cube('beak_mask',[-2,30,-8],[4,2,2],'iron')
        f.cube('beak_mask',[-1,29,-9],[2,2,1],'purple')
        f.cube('beak_mask',[-3,32,-8],[2,2,2],'shadow')
        f.cube('beak_mask',[1,32,-8],[2,2,2],'shadow')
        f.cube('beak_mask',[-2,32,-10],[1,1,1],'purple')
        f.cube('beak_mask',[2,32,-10],[1,1,1],'purple')
        f.cube('beak_mask',[-1,29,-9],[2,3,2],'bone_light')
        f.cube('beak_mask',[-3,27,-6],[6,2,3],'bone_light')
        f.cube('hood_shell',[-1,37,-2],[2,3,3],'purple')
        f.cube('hood_shell',[-6,31,-1],[2,7,5],'iron',rotation=[0,0,-10])
        f.cube('hood_shell',[4,31,-1],[2,7,5],'iron',rotation=[0,0,10])
        # Arms: skeletal joints with plated forearms and archer's bracers.
        f.cube('draw_arm',[5,19,-2],[4,7,5],'bone')
        f.cube('draw_arm',[6,14,-3],[3,7,4],'iron')
        f.cube('draw_arm',[5,12,-4],[4,3,5],'leather')
        f.cube('draw_arm',[5,21,-5],[5,4,3],'iron')
        f.cube('hook_arm',[-9,19,-2],[4,7,5],'bone')
        f.cube('hook_arm',[-9,14,-3],[3,7,4],'iron')
        f.cube('hook_arm',[-10,12,-4],[4,3,5],'leather')
        f.cube('hook_arm',[-10,21,-5],[5,4,3],'iron')
        f.cube('draw_arm',[7,10,-6],[1,3,2],'bone_light')
        f.cube('draw_arm',[9,10,-5],[1,3,2],'bone_light')
        f.cube('hook_arm',[-10,10,-6],[1,3,2],'bone_light')
        f.cube('hook_arm',[-12,10,-5],[1,3,2],'bone_light')
        # Legs: real thighs, knee plates, greaves and wide boots.
        f.cube('stilt_leg_left',[1,5,-2],[5,7,5],'black')
        f.cube('stilt_leg_left',[1,1,-3],[5,5,6],'iron')
        f.cube('stilt_leg_left',[0,0,-6],[7,2,9],'leather')
        f.cube('stilt_leg_left',[1,7,-5],[5,3,2],'bone')
        f.cube('stilt_leg_right',[-6,5,-2],[5,7,5],'black')
        f.cube('stilt_leg_right',[-6,1,-3],[5,5,6],'iron')
        f.cube('stilt_leg_right',[-7,0,-6],[7,2,9],'leather')
        f.cube('stilt_leg_right',[-6,7,-5],[5,3,2],'bone')
        # Quiver / shoulder feathers / arrows
        f.cube('quiver',[-3,20,4],[6,11,4],'leather')
        f.cube('quiver',[-2,29,4],[4,2,4],'iron')
        for x in (-2,0,2):
            f.cube('quiver',[x,30,4],[1,6,1],'bone_light',rotation=[0,0,(x-0.5)*5])
        f.cube('shoulder_quill',[-9,25,0],[4,5,5],'bone')
        f.cube('shoulder_quill',[5,25,0],[4,5,5],'bone')
        f.cube('shoulder_quill',[-10,29,1],[3,7,3],'iron',rotation=[0,0,-28])
        f.cube('shoulder_quill',[7,29,1],[3,7,3],'iron',rotation=[0,0,28])
        # tattered split tabard and belt
        f.cube('waist_tasset',[-6,8,1],[12,7,2],'cloth')
        f.cube('waist_tasset',[-5,5,0],[4,5,2],'black',rotation=[0,0,-5])
        f.cube('waist_tasset',[1,4,0],[4,6,2],'black',rotation=[0,0,7])
        add_bow(f,'wood','purple',1,0,'standard')
    elif variant=='spectral':
        # No heavy cuirass: a floating rib cage and a visible soul-core define a ghost archer.
        f.cube('spine_lattice',[-2,11,-2],[4,15,3],'cyan_dark')
        f.cube('spine_lattice',[-5,18,-3],[10,2,2],'cyan')
        for y,w in ((15,8),(18,10),(21,8),(24,6)):
            f.cube('spine_lattice',[-w/2,y,-5],[w,1,2],'bone_light')
        f.cube('spine_lattice',[-2,17,-7],[4,5,2],'cyan')
        f.cube('spine_lattice',[-1,18,-8],[2,3,1],'cyan_dark')
        f.cube('back_mantle',[-4,15,3],[8,15,2],'cyan_dark')
        f.cube('back_mantle',[-7,8,4],[4,12,2],'cyan',rotation=[0,0,-18])
        f.cube('back_mantle',[3,7,4],[4,13,2],'cyan',rotation=[0,0,20])
        # elongated spectral helm and luminous eyes
        f.cube('beak_mask',[-3,29,-4],[6,7,5],'bone_light')
        f.cube('hood_shell',[-4,30,-3],[8,9,6],'cyan_dark')
        f.cube('hood_shell',[-3,36,-2],[6,5,5],'cyan',rotation=[0,0,0])
        f.cube('beak_mask',[-3,32,-7],[2,2,2],'cyan')
        f.cube('beak_mask',[1,32,-7],[2,2,2],'cyan')
        f.cube('hood_shell',[-1,37,-2],[2,5,3],'bone_light')
        f.cube('beak_mask',[-2,28,-6],[4,2,2],'cyan_dark')
        # thin ghost arms with floating vambraces
        f.cube('draw_arm',[5,20,-2],[2,8,3],'bone_light')
        f.cube('draw_arm',[5,14,-3],[2,7,3],'cyan')
        f.cube('draw_arm',[4,12,-4],[4,2,4],'cyan_dark')
        f.cube('hook_arm',[-7,20,-2],[2,8,3],'bone_light')
        f.cube('hook_arm',[-7,14,-3],[2,7,3],'cyan')
        f.cube('hook_arm',[-8,12,-4],[4,2,4],'cyan_dark')
        # elongated shroud instead of boots/armour
        f.cube('stilt_leg_left',[1,3,-1],[3,9,3],'cyan_dark')
        f.cube('stilt_leg_left',[0,0,0],[5,5,4],'cyan')
        f.cube('stilt_leg_right',[-4,3,-1],[3,9,3],'cyan_dark')
        f.cube('stilt_leg_right',[-5,0,0],[5,5,4],'cyan')
        f.cube('waist_tasset',[-5,5,2],[10,10,2],'cyan_dark')
        f.cube('waist_tasset',[-7,1,3],[4,10,2],'cyan',rotation=[0,0,-12])
        f.cube('waist_tasset',[3,1,3],[4,11,2],'cyan',rotation=[0,0,12])
        # spectral wing-fins: broad swept silhouette, unique to this archetype
        f.extra('spectral_left_wing',[-5,25,5],'shoulder_quill',[-12,0,-18])
        f.extra('spectral_right_wing',[5,25,5],'shoulder_quill',[12,0,18])
        f.cube('spectral_left_wing',[-14,20,5],[5,15,2],'cyan',rotation=[0,0,-32])
        f.cube('spectral_left_wing',[-19,24,6],[5,13,2],'bone_light',rotation=[0,0,-47])
        f.cube('spectral_left_wing',[-23,29,6],[4,11,2],'cyan_dark',rotation=[0,0,-55])
        f.cube('spectral_right_wing',[9,20,5],[5,15,2],'cyan',rotation=[0,0,32])
        f.cube('spectral_right_wing',[14,24,6],[5,13,2],'bone_light',rotation=[0,0,47])
        f.cube('spectral_right_wing',[19,29,6],[4,11,2],'cyan_dark',rotation=[0,0,55])
        f.cube('quiver',[-2,25,4],[4,9,3],'cyan_dark')
        for x in (-1,1): f.cube('quiver',[x,32,4],[1,6,1],'bone_light')
        add_bow(f,'cyan','bone_light',1,-1,'spectral')
        if stage=='exalted':
            f.extra('spectral_halo',[0,34,6],'beak_mask')
            f.cube('spectral_halo',[-8,37,5],[16,2,2],'cyan')
            f.cube('spectral_halo',[-7,39,5],[2,4,2],'bone_light')
            f.cube('spectral_halo',[5,39,5],[2,4,2],'bone_light')
            for x in (-1,1):
                f.cube('spectral_left_wing',[-21+x*2,34,6],[3,9,2],'cyan',rotation=[0,0,-55])
                f.cube('spectral_right_wing',[17+x*2,34,6],[3,9,2],'cyan',rotation=[0,0,55])
            f.cube('back_mantle',[-2,4,5],[4,12,2],'bone_light')
    elif variant=='royal':
        # heavier and broad shouldered, built around a plated noble cuirass
        f.cube('spine_lattice',[-7,12,-4],[14,14,7],'black')
        f.cube('spine_lattice',[-6,15,-6],[12,9,3],'gold')
        f.cube('spine_lattice',[-5,16,-8],[10,6,2],'gold_light')
        f.cube('spine_lattice',[-2,17,-10],[4,4,2],'purple')
        f.cube('spine_lattice',[-1,18,-11],[2,2,1],'cyan')
        f.cube('spine_lattice',[-8,11,-5],[16,3,9],'gold')
        f.cube('back_mantle',[-9,13,3],[18,17,3],'cloth')
        f.cube('back_mantle',[-11,7,4],[7,12,3],'purple',rotation=[0,0,-8])
        f.cube('back_mantle',[4,7,4],[7,12,3],'purple',rotation=[0,0,8])
        # royal face and crown silhouette
        f.cube('beak_mask',[-4,28,-5],[8,8,7],'bone_light')
        f.cube('hood_shell',[-5,29,-3],[10,10,7],'black')
        f.cube('hood_shell',[-6,33,-4],[12,3,8],'gold')
        f.cube('beak_mask',[-4,31,-9],[8,2,2],'gold_light')
        f.cube('beak_mask',[-3,32,-10],[2,2,1],'purple')
        f.cube('beak_mask',[1,32,-10],[2,2,1],'purple')
        f.cube('beak_mask',[-1,29,-10],[2,3,1],'gold_light')
        f.cube('beak_mask',[-3,27,-8],[6,2,2],'gold')
        # crown points project upward and sideways
        f.cube('hood_shell',[-6,36,-2],[3,5,3],'gold',rotation=[0,0,-20])
        f.cube('hood_shell',[-1,37,-2],[3,7,3],'gold_light')
        f.cube('hood_shell',[3,36,-2],[3,5,3],'gold',rotation=[0,0,20])
        f.cube('hood_shell',[-1,41,-2],[2,3,2],'purple')
        # broad pauldrons and plate vambraces
        f.cube('draw_arm',[5,21,-2],[7,6,6],'gold')
        f.cube('draw_arm',[7,15,-3],[4,8,5],'black')
        f.cube('draw_arm',[6,12,-4],[5,4,6],'gold_light')
        f.cube('hook_arm',[-12,21,-2],[7,6,6],'gold')
        f.cube('hook_arm',[-11,15,-3],[4,8,5],'black')
        f.cube('hook_arm',[-11,12,-4],[5,4,6],'gold_light')
        # reinforced greaves and pointed boots
        for b,x in [('stilt_leg_left',1),('stilt_leg_right',-6)]:
            f.cube(b,[x,5,-2],[5,8,6],'black')
            f.cube(b,[x,1,-4],[5,6,7],'gold')
            f.cube(b,[x-1,0,-8],[7,2,10],'gold_light')
            f.cube(b,[x,8,-5],[5,3,3],'gold_light')
        f.cube('waist_tasset',[-7,5,0],[14,9,3],'purple')
        f.cube('waist_tasset',[-5,3,-1],[10,5,3],'gold')
        f.cube('shoulder_quill',[-11,25,1],[6,8,6],'gold')
        f.cube('shoulder_quill',[5,25,1],[6,8,6],'gold')
        f.cube('quiver',[-3,23,5],[6,12,4],'black')
        f.cube('quiver',[-2,31,5],[4,2,4],'gold')
        for x in (-2,0,2): f.cube('quiver',[x,32,5],[1,7,1],'gold_light')
        add_bow(f,'gold','purple',1,0,'royal')
        if stage=='exalted':
            f.cube('back_mantle',[-13,14,5],[5,18,2],'gold',rotation=[0,0,-18])
            f.cube('back_mantle',[8,14,5],[5,18,2],'gold',rotation=[0,0,18])
            f.cube('hood_shell',[-8,40,-1],[16,2,4],'gold_light')
            f.cube('hood_shell',[-2,42,-2],[4,4,3],'gold')
            f.cube('spine_lattice',[-8,10,-7],[16,2,2],'gold_light')
    elif variant=='corrupted':
        # Asymmetrical mutation: one massive growth, one long arm, torn cloth and a fractured bow.
        f.cube('spine_lattice',[-5,12,-3],[10,14,6],'corrupt')
        f.cube('spine_lattice',[-4,15,-5],[8,8,3],'black')
        f.cube('spine_lattice',[-3,16,-7],[6,5,2],'red')
        f.cube('spine_lattice',[-1,17,-8],[3,3,1],'red')
        f.cube('spine_lattice',[-7,11,-4],[13,3,8],'leather')
        f.cube('back_mantle',[-5,13,3],[10,16,3],'black')
        f.cube('back_mantle',[-10,4,4],[6,15,3],'corrupt',rotation=[0,0,-20])
        f.cube('back_mantle',[1,7,4],[4,11,3],'corrupt',rotation=[0,0,14])
        # split helm, horn and cracked mask
        f.cube('beak_mask',[-3,28,-4],[7,8,6],'bone')
        f.cube('hood_shell',[-5,29,-3],[10,9,7],'black')
        f.cube('beak_mask',[-3,31,-8],[5,2,2],'corrupt')
        f.cube('beak_mask',[-1,31,-10],[3,3,1],'red')
        f.cube('beak_mask',[2,32,-10],[1,2,1],'red')
        f.cube('beak_mask',[-3,27,-7],[6,2,2],'bone_light')
        f.cube('hood_shell',[-7,34,-2],[3,8,3],'corrupt',rotation=[0,0,-28])
        f.cube('hood_shell',[2,35,-2],[4,11,3],'corrupt',rotation=[0,0,28])
        f.cube('hood_shell',[-6,39,-2],[2,5,3],'red',rotation=[0,0,-40])
        # malformed limbs
        f.cube('draw_arm',[5,20,-2],[4,8,4],'bone')
        f.cube('draw_arm',[5,14,-3],[4,8,5],'corrupt')
        f.cube('draw_arm',[4,11,-5],[6,4,7],'red')
        f.cube('draw_arm',[6,9,-5],[2,6,2],'corrupt',rotation=[0,0,18])
        f.cube('hook_arm',[-10,19,-2],[4,8,4],'bone')
        f.cube('hook_arm',[-10,13,-3],[4,7,5],'corrupt')
        f.cube('hook_arm',[-12,10,-5],[7,5,7],'red')
        f.cube('hook_arm',[-13,7,-6],[2,7,2],'corrupt',rotation=[0,0,-20])
        # mismatched legs: one heavy, one skeletal stilt
        f.cube('stilt_leg_left',[1,5,-2],[6,8,6],'corrupt')
        f.cube('stilt_leg_left',[0,1,-4],[7,6,8],'black')
        f.cube('stilt_leg_left',[-1,0,-8],[9,2,10],'red')
        f.cube('stilt_leg_right',[-5,4,-2],[3,10,3],'bone')
        f.cube('stilt_leg_right',[-6,0,-4],[5,4,7],'corrupt')
        f.cube('waist_tasset',[-6,6,1],[12,10,3],'black')
        f.cube('waist_tasset',[-10,1,3],[5,11,2],'corrupt',rotation=[0,0,-15])
        f.cube('waist_tasset',[3,2,3],[4,9,2],'corrupt',rotation=[0,0,12])
        # jagged shoulder thorns / diseased quiver
        f.cube('shoulder_quill',[-10,24,0],[7,7,6],'corrupt')
        f.cube('shoulder_quill',[-13,30,1],[3,9,3],'red',rotation=[0,0,-25])
        f.cube('shoulder_quill',[5,25,0],[4,5,5],'black')
        f.cube('quiver',[-3,23,4],[6,10,4],'black')
        for x in (-2,1): f.cube('quiver',[x,30,4],[1,7,1],'red',rotation=[0,0,x*3])
        # branch-bow uses corrupted spikes
        add_bow(f,'corrupt','red',1,1,'corrupted')
        f.cube('bow_frame',[13,31,-7],[3,8,3],'red',rotation=[0,0,30])
        f.cube('bow_frame',[10,5,-7],[3,8,3],'corrupt',rotation=[0,0,-28])
        if stage=='exalted':
            f.cube('shoulder_quill',[-15,29,3],[3,12,3],'red',rotation=[0,0,-34])
            f.cube('shoulder_quill',[-11,34,4],[3,10,3],'corrupt',rotation=[0,0,-48])
            f.cube('hood_shell',[-8,36,0],[3,9,3],'red',rotation=[0,0,-38])
            f.cube('back_mantle',[-8,2,6],[4,15,3],'red',rotation=[0,0,-28])
            f.cube('spine_lattice',[-6,18,-8],[2,8,2],'red',rotation=[0,0,-22])
            f.cube('spine_lattice',[4,20,0],[3,12,3],'corrupt',rotation=[0,0,25])

    # universal progression distinction: exalted forms gain more elaborate, not merely recoloured, details.
    # keep Standard as its own baseline appearance; evolutionary archetypes are full alternate bodies.
    return f

# Standard body
standard=Form('geometry.gravebound.bone_archer','standard')
add_base_archer(standard,'standard')
# Six fully modelled evolutions; no base skeleton cubes are retained under these forms.
forms=[]
for style in ('spectral','royal','corrupted'):
    forms.append(Form(f'geometry.gravebound.bone_archer_evolution_{style}_ascendant',style,'ascendant'))
    forms.append(Form(f'geometry.gravebound.bone_archer_evolution_{style}_exalted',style,'exalted'))
    add_base_archer(forms[-2],style,'ascendant')
    add_base_archer(forms[-1],style,'exalted')

# Build materials and invisible 1x1 alpha texture.
for style in PALETTES: make_atlas(style)
Image.new('RGBA',(16,16),(0,0,0,0)).save(TEX/'invisible.png')

# Replace Bone Archer base geometry. Existing rank geometry files continue to exist separately.
base_doc={'format_version':'1.12.0','minecraft:geometry':[standard.build()]}
(MODELS/'bone_archer.geo.json').write_text(json.dumps(base_doc,indent=2)+'\n')
# Add standard slot followed by spectral/royal/corrupted ascendant/exalted in render-controller order.
standard_evolution=standard.build()
standard_evolution['description']['identifier']='geometry.gravebound.bone_archer_evolution_standard'
evo_forms=[standard_evolution]
# Geometry slot 0 is hidden with a transparent texture when Standard base model is visible.
# Evolution slots 1-6 are distinct standalone model geometries.
for style in ('spectral','royal','corrupted'):
    for stage in ('ascendant','exalted'):
        f=next(x for x in forms if x.style==style and x.stage==stage)
        evo_forms.append(f.build())
(MODELS/'bone_archer_evolution.geo.json').write_text(json.dumps({'format_version':'1.12.0','minecraft:geometry':evo_forms},indent=2)+'\n')

# Client entity gets dedicated rendering controllers and custom texture atlases.
client_path=RP/'entity'/'bone_archer.entity.json'
client=json.loads(client_path.read_text())
desc=client['minecraft:client_entity']['description']
desc['textures'].update({
 'standard_model':'textures/entity/bone_archer_forms/standard',
 'invisible':'textures/entity/bone_archer_forms/invisible',
 'evolution_spectral':'textures/entity/bone_archer_forms/spectral',
 'evolution_royal':'textures/entity/bone_archer_forms/royal',
 'evolution_corrupted':'textures/entity/bone_archer_forms/corrupted',
})
desc['render_controllers']=['controller.render.gravebound_bone_archer_base','controller.render.gravebound_bone_archer_evolution']
client_path.write_text(json.dumps(client,indent=2)+'\n')

# Clone global controllers: preserve rank/doctrine geometry channel, and use mark_variant solely for visual forms.
rc_path=RP/'render_controllers'/'gravebound.render_controllers.json'
rc_doc=json.loads(rc_path.read_text())
base_rc=copy.deepcopy(rc_doc['render_controllers']['controller.render.gravebound'])
base_rc['textures']=[
 'query.mark_variant > 0.0 ? Texture.invisible : (query.variant == 0.0 ? Texture.standard_model : Array.gravebound_skins[math.clamp(query.variant, 0.0, 41.0)])'
]
rc_doc['render_controllers']['controller.render.gravebound_bone_archer_base']=base_rc
evo_rc=copy.deepcopy(rc_doc['render_controllers']['controller.render.gravebound_evolution'])
evo_rc['arrays']['textures']['Array.gravebound_evolution_skins']=[
 'Texture.invisible','Texture.evolution_spectral','Texture.evolution_royal','Texture.evolution_corrupted',
 'Texture.evolution_spectral','Texture.evolution_royal','Texture.evolution_corrupted'
]
rc_doc['render_controllers']['controller.render.gravebound_bone_archer_evolution']=evo_rc
rc_path.write_text(json.dumps(rc_doc,indent=2)+'\n')

print('Built Bone Archer redesign source:')
print('Standard geometry cubes:',sum(len(b.get('cubes',[])) for b in standard.bones))
for f in forms:
    print(f.identifier, 'bones=',len(f.bones),'cubes=',sum(len(b.get('cubes',[])) for b in f.bones))
print('Textures:',*[p.name for p in sorted(TEX.glob('*.png'))])
