from pathlib import Path
import json, random, math
from PIL import Image, ImageDraw
ROOT=Path('/mnt/data/gravebound/current'); RP=ROOT/'src/RP'
MODEL=RP/'models/entity/bone_archer.geo.json'; TEX=RP/'textures/entity/bone_archer_forms/standard.png'
# Hand-authored atlas: aged ivory, soot-black iron, wine cloth, worn leather, muted brass, soul-amber.
materials={
 'ivory':(205,197,174),'ivory_hi':(239,228,201),'ivory_shadow':(118,112,101),
 'iron':(66,72,79),'iron_hi':(112,119,122),'obsidian':(25,29,35),
 'cloth':(53,34,43),'cloth_hi':(91,51,59),'leather':(91,62,43),
 'brass':(139,102,54),'brass_hi':(205,165,91),'soul':(213,137,55),
 'soul_dark':(104,53,33),'wood':(89,55,36),'wood_hi':(143,93,52)}
keys=list(materials); atlas=Image.new('RGBA',(256,256),(0,0,0,0)); draw=ImageDraw.Draw(atlas)
rng=random.Random(72241)
for i,k in enumerate(keys):
 x=(i%4)*64; y=(i//4)*64; base=materials[k]
 for py in range(64):
  for px in range(64):
   n=rng.randint(-13,13); edge=min(px,py,63-px,63-py); shade=.68 if edge<2 else (.88 if edge<5 else 1)
   # Fine chipped grain and diagonal scratches.
   if (px+py*2)%19==0: n-=13
   if py%17==0 and 5<px<59: n+=7
   col=tuple(max(0,min(255,int((v+n)*shade))) for v in base)
   atlas.putpixel((x+px,y+py),(*col,255))
 if k in ('ivory','ivory_hi','iron','iron_hi'):
  for j in range(4):
   xx=x+9+j*13; draw.line((xx,y+12,xx+4,y+48),fill=(*tuple(min(255,int(v*1.15)) for v in base),255),width=1)
 if k in ('cloth','cloth_hi','leather'):
  for yy in (y+12,y+26,y+40,y+54): draw.line((x+5,yy,x+58,yy),fill=(*tuple(int(v*.72) for v in base),255),width=1)
 if k in ('brass','brass_hi','soul'):
  draw.line((x+6,y+8,x+57,y+8),fill=(*tuple(min(255,int(v*1.25)) for v in base),255),width=2)
atlas.save(TEX)

bones=[]; by={}
def bone(name,pivot,parent=None,rotation=None):
 b={'name':name,'pivot':pivot,'cubes':[]}
 if parent:b['parent']=parent
 if rotation:b['rotation']=rotation
 bones.append(b);by[name]=b

def cube(b,origin,size,mat,rot=None,inflate=None):
 i=keys.index(mat); c={'origin':list(origin),'size':list(size),'uv':[(i%4)*64+2,(i//4)*64+2]}
 if rot:c['rotation']=rot; c['pivot']=[origin[0]+size[0]/2,origin[1]+size[1]/2,origin[2]+size[2]/2]
 if inflate is not None:c['inflate']=inflate
 by[b]['cubes'].append(c)

# Animation-compatible pivots; all anatomy is new, not layered over the previous villager-like mesh.
bone('root',[0,0,0]); bone('spine_lattice',[0,18,0],'root'); bone('beak_mask',[0,31,0],'spine_lattice')
bone('draw_arm',[7,24,0],'spine_lattice'); bone('hook_arm',[-7,24,0],'spine_lattice')
bone('stilt_leg_left',[3,11,0],'root'); bone('stilt_leg_right',[-3,11,0],'root')
bone('bow_frame',[-15,20,-7],'root'); bone('shoulder_quill',[0,25,1],'spine_lattice')
bone('back_mantle',[0,22,4],'spine_lattice'); bone('hood_shell',[0,33,1],'beak_mask')
bone('quiver',[-1,24,5],'spine_lattice'); bone('waist_tasset',[0,12,1],'spine_lattice')


# Torso: narrow, tapering exposed rib frame inside a broken funerary cuirass.
cube('spine_lattice',[-4,12,-2],[8,14,5],'obsidian')
cube('spine_lattice',[-3,13,-4],[6,11,2],'ivory_shadow')
cube('spine_lattice',[-2,13,-5],[4,10,2],'obsidian')
# Sternum and soul reliquary.
cube('spine_lattice',[-1,16,-6],[2,8,2],'ivory_hi')
cube('spine_lattice',[-4,15,-5],[8,1,2],'ivory')
cube('spine_lattice',[-5,18,-5],[10,1,2],'ivory')
cube('spine_lattice',[-4,21,-5],[8,1,2],'ivory')
cube('spine_lattice',[-3,24,-4],[6,1,2],'ivory')
cube('spine_lattice',[-2,16,-7],[4,5,1],'iron')
cube('spine_lattice',[-1,17,-8],[2,3,1],'soul')
cube('spine_lattice',[-2,12,-4],[4,2,2],'brass')
# Back mantle: one long torn half-cloak and separate narrow trailing strips.
cube('back_mantle',[-5,15,3],[10,14,2],'cloth')
cube('back_mantle',[-5,8,4],[5,8,2],'cloth_hi',rot=[5,0,-7])
cube('back_mantle',[0,7,4],[4,11,2],'cloth',rot=[-4,0,9])
cube('back_mantle',[-6,12,5],[2,9,1],'leather',rot=[0,0,-12])
# Head: angular skull with cheek hollows, brow ridge and split crown. No nose/beak.
cube('beak_mask',[-3,30,-4],[6,6,5],'ivory')
cube('beak_mask',[-4,31,-5],[2,3,2],'ivory_shadow'); cube('beak_mask',[2,31,-5],[2,3,2],'ivory_shadow')
cube('beak_mask',[-3,34,-4],[6,2,4],'ivory_hi')
# Deep eye sockets and tiny ember pinlights, recessed into the skull.
cube('beak_mask',[-3,32,-6],[2,2,1],'obsidian'); cube('beak_mask',[1,32,-6],[2,2,1],'obsidian')
cube('beak_mask',[-2,32,-7],[1,1,1],'soul'); cube('beak_mask',[2,32,-7],[1,1,1],'soul')
# A dark nasal hollow sits flush in the skull; the jaw is split into two fangs.
cube('beak_mask',[-1,30,-6],[2,1,1],'obsidian')
cube('beak_mask',[-3,28,-5],[2,2,2],'ivory_hi'); cube('beak_mask',[1,28,-5],[2,2,2],'ivory_hi')
# Hood is a deep cowl framing skull, not a villager hood.
cube('hood_shell',[-5,31,-2],[2,9,7],'obsidian'); cube('hood_shell',[3,31,-2],[2,9,7],'obsidian')
cube('hood_shell',[-5,35,-1],[4,5,5],'iron',rot=[0,0,-13])
cube('hood_shell',[1,35,-1],[4,5,5],'obsidian',rot=[0,0,13])
cube('hood_shell',[-4,30,3],[8,2,2],'cloth_hi')
# Broken crown: three swept-back antler spines, distinct archer silhouette.
cube('hood_shell',[-4,36,0],[2,5,2],'ivory_shadow',rot=[0,0,-18])
cube('hood_shell',[-5,40,0],[2,4,2],'ivory_hi',rot=[0,0,-32])
cube('hood_shell',[2,36,0],[2,6,2],'ivory_shadow',rot=[0,0,15])
cube('hood_shell',[3,41,0],[2,4,2],'ivory_hi',rot=[0,0,28])
cube('hood_shell',[-1,37,1],[2,4,2],'brass')
# Shoulders deliberately asymmetric: one plated pauldron, one exposed joint + mantle clasp.
cube('shoulder_quill',[-11,24,-2],[6,5,6],'iron',rot=[0,0,-12])
cube('shoulder_quill',[-12,25,-3],[4,3,7],'ivory',rot=[0,0,-12])
cube('shoulder_quill',[-12,27,-2],[2,4,3],'brass',rot=[0,0,-18])
cube('shoulder_quill',[5,24,-1],[4,4,4],'ivory_shadow')
cube('shoulder_quill',[6,26,-2],[3,2,5],'iron')
cube('shoulder_quill',[-1,25,4],[3,3,2],'brass')
# Arms: long, jointed, skeletal forearms with fitted bracers.
cube('draw_arm',[6,19,-2],[3,7,4],'ivory'); cube('draw_arm',[7,13,-3],[3,7,4],'ivory_shadow')
cube('draw_arm',[6,13,-5],[5,3,2],'iron'); cube('draw_arm',[6,20,-4],[5,2,2],'brass')
cube('draw_arm',[8,11,-4],[2,3,2],'ivory_hi')
cube('hook_arm',[-9,19,-2],[3,7,4],'ivory'); cube('hook_arm',[-10,13,-3],[3,7,4],'ivory_shadow')
cube('hook_arm',[-13,19,-5],[5,3,4],'ivory'); cube('hook_arm',[-15,19,-7],[3,3,3],'ivory_hi')
cube('hook_arm',[-11,13,-5],[5,3,2],'iron'); cube('hook_arm',[-10,20,-4],[5,2,2],'brass')
cube('hook_arm',[-11,11,-4],[2,3,2],'ivory_hi')
# Legs: long, uneven greaves and articulated knees; less stocky than the old model.
cube('stilt_leg_left',[1,5,-2],[4,7,4],'obsidian'); cube('stilt_leg_left',[1,1,-3],[4,5,5],'iron')
cube('stilt_leg_left',[0,6,-4],[5,2,2],'ivory'); cube('stilt_leg_left',[0,0,-6],[6,2,8],'leather')
cube('stilt_leg_right',[-5,5,-2],[4,7,4],'obsidian'); cube('stilt_leg_right',[-5,1,-3],[4,5,5],'iron')
cube('stilt_leg_right',[-6,6,-4],[5,2,2],'ivory'); cube('stilt_leg_right',[-6,0,-6],[6,2,8],'leather')
# Waist harness, split tabard and belt hardware.
cube('waist_tasset',[-5,10,-3],[10,3,7],'leather')
cube('waist_tasset',[-5,5,-2],[4,6,2],'cloth_hi',rot=[0,0,-7])
cube('waist_tasset',[1,4,-2],[4,7,2],'cloth',rot=[0,0,9])
cube('waist_tasset',[-1,10,-5],[2,2,1],'brass')
# Quiver sits high across back; visible fletched arrows, not a random shoulder spike.
cube('quiver',[-3,22,5],[6,10,4],'leather'); cube('quiver',[-3,30,5],[6,2,4],'iron')
for x in (-2,0,2): cube('quiver',[x,30,5],[1,6,1],'ivory_hi',rot=[0,0,(x)*4])

# Purpose-built recurve bow in the left hand. The limbs sweep away from the grip
# and return inward at the tips, so it reads as a bow rather than a vertical staff.
cube('bow_frame',[-18,7,-7],[3,7,3],'wood',rot=[0,0,18])
cube('bow_frame',[-19,3,-7],[3,5,3],'wood_hi',rot=[0,0,34])
cube('bow_frame',[-17,14,-7],[3,8,3],'wood')
cube('bow_frame',[-17,23,-7],[3,8,3],'wood_hi',rot=[0,0,-14])
cube('bow_frame',[-19,31,-7],[3,6,3],'wood',rot=[0,0,-30])
cube('bow_frame',[-15,7,-9],[1,25,1],'ivory_hi') # taut string
cube('bow_frame',[-17,18,-10],[4,4,3],'brass') # wrapped grip aligned with palm
cube('bow_frame',[-16,19,-11],[2,2,1],'soul')
cube('bow_frame',[-20,1,-9],[4,2,3],'iron'); cube('bow_frame',[-20,36,-9],[4,2,3],'iron')
# Nocked arrow projects toward the target, not sideways across the body.
cube('bow_frame',[-17,19,-20],[1,1,11],'wood_hi')
cube('bow_frame',[-18,18,-21],[3,3,2],'iron')
cube('bow_frame',[-17,19,-10],[1,2,3],'ivory_hi')
cube('bow_frame',[-18,19,-9],[3,1,2],'cloth_hi')

geo={'description':{'identifier':'geometry.gravebound.bone_archer','texture_width':256,'texture_height':256,
 'visible_bounds_width':5.0,'visible_bounds_height':4.8,'visible_bounds_offset':[0,1.0,0]},'bones':bones}
wrapper={'format_version':'1.12.0','minecraft:geometry':[geo]}
MODEL.write_text(json.dumps(wrapper,indent=2))
print('wrote',MODEL,'bones',len(bones),'cubes',sum(len(b['cubes']) for b in bones),'texture',TEX)
