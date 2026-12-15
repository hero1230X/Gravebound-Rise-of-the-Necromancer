import json, pathlib, numpy as np
from PIL import Image
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
project=pathlib.Path(__file__).resolve().parents[1]
root=project/'src/RP'
base=json.loads((root/'models/entity/bone_archer.geo.json').read_text())['minecraft:geometry'][0]
evo=json.loads((root/'models/entity/bone_archer_evolution.geo.json').read_text())['minecraft:geometry']
items=[('Standard','standard',base),('Spectral','spectral',evo[1]),('Royal','royal',evo[3]),('Corrupted','corrupted',evo[5])]

def rotmat(euler):
 x,y,z=np.radians(euler); Rx=np.array([[1,0,0],[0,np.cos(x),-np.sin(x)],[0,np.sin(x),np.cos(x)]])
 Ry=np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]])
 Rz=np.array([[np.cos(z),-np.sin(z),0],[np.sin(z),np.cos(z),0],[0,0,1]])
 return Rz@Ry@Rx

def mesh_cube(cube, tex):
 o=np.array(cube['origin'],float); s=np.array(cube['size'],float)
 v=np.array([[o[0],o[1],o[2]],[o[0]+s[0],o[1],o[2]],[o[0]+s[0],o[1]+s[1],o[2]],[o[0],o[1]+s[1],o[2]],
 [o[0],o[1],o[2]+s[2]],[o[0]+s[0],o[1],o[2]+s[2]],[o[0]+s[0],o[1]+s[1],o[2]+s[2]],[o[0],o[1]+s[1],o[2]+s[2]]],float)
 if 'rotation' in cube:
  p=np.array(cube.get('pivot',o+s/2),float); R=rotmat(cube['rotation']); v=(v-p)@R.T+p
 v=v[:,[0,2,1]]
 faces=[[0,1,2,3],[5,4,7,6],[4,0,3,7],[1,5,6,2],[4,5,1,0],[3,2,6,7]]
 uv=cube.get('uv',[3,3]); x=int(max(0,min(tex.width-1,uv[0]+16))); y=int(max(0,min(tex.height-1,uv[1]+16)))
 col=np.array(tex.getpixel((x,y))[:3])/255
 cols=[np.clip(col*k,0,1) for k in (.95,.55,.72,1.05,.65,1.13)]
 return [[v[i] for i in face] for face in faces],cols

def draw(ax,g,tex):
 for b in g['bones']:
  for c in b.get('cubes',[]):
   polys,cols=mesh_cube(c,tex)
   ax.add_collection3d(Poly3DCollection(polys,facecolors=cols,edgecolors=(.025,.02,.035,.9),linewidths=.32))

fig=plt.figure(figsize=(16,10),dpi=160,facecolor='#11131a')
for i,(label,style,geo) in enumerate(items,1):
 ax=fig.add_subplot(2,2,i,projection='3d',facecolor='#171923')
 tex=Image.open(root/f'textures/entity/bone_archer_forms/{style}.png').convert('RGBA')
 draw(ax,geo,tex)
 ax.view_init(elev=18,azim=-64); ax.set_proj_type('ortho')
 # Tighter framing makes the weapon and armour readable at a glance.
 if label=='Spectral': bounds=((-29,29),(-15,15),(-2,46))
 elif label=='Royal': bounds=((-23,30),(-16,16),(-2,46))
 elif label=='Corrupted': bounds=((-25,30),(-16,16),(-2,46))
 else: bounds=((-23,30),(-16,16),(-2,46))
 ax.set_xlim(*bounds[0]); ax.set_ylim(*bounds[1]); ax.set_zlim(*bounds[2])
 ax.set_box_aspect((bounds[0][1]-bounds[0][0],bounds[1][1]-bounds[1][0],bounds[2][1]-bounds[2][0])); ax.set_axis_off()
 ax.set_title(label,fontsize=20,color='white',pad=4,weight='bold')
fig.suptitle('BONE ARCHER — FOUR DISTINCT MODEL SILHOUETTES\nGeometry preview generated from the Bedrock JSON meshes (not an in-game render)',fontsize=17,color='#eee8fa',y=.98)
fig.tight_layout(rect=[0,0,1,.94],w_pad=1,h_pad=1)
out=str(project/'docs/previews/Bone_Archer_Pilot_Geometry_Preview.png')
fig.savefig(out,facecolor=fig.get_facecolor(),bbox_inches='tight')
print(out)
