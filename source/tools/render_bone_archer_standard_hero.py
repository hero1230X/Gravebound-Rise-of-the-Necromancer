import pathlib,json,math,numpy as np
from PIL import Image
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
P=pathlib.Path(__file__).resolve().parents[1]; RP=P/'src/RP'
g=json.loads((RP/'models/entity/bone_archer.geo.json').read_text())['minecraft:geometry'][0]
t=Image.open(RP/'textures/entity/bone_archer_forms/standard.png').convert('RGBA')
def R(v):
 x,y,z=np.radians(v); Rx=np.array([[1,0,0],[0,np.cos(x),-np.sin(x)],[0,np.sin(x),np.cos(x)]]); Ry=np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]]); Rz=np.array([[np.cos(z),-np.sin(z),0],[np.sin(z),np.cos(z),0],[0,0,1]]); return Rz@Ry@Rx
def col(c):
 u=c['uv']['north']; x=int(u['uv'][0]+u['uv_size'][0]/2); y=int(u['uv'][1]+u['uv_size'][1]/2); return np.array(t.getpixel((x,y))[:3])/255
def draw(ax):
 for b in g['bones']:
  for c in b.get('cubes',[]):
   o=np.array(c['origin'],float); s=np.array(c['size'],float); x,y,z=o; X,Y,Z=o+s
   v=np.array([[x,y,z],[X,y,z],[X,Y,z],[x,Y,z],[x,y,Z],[X,y,Z],[X,Y,Z],[x,Y,Z]])
   if c.get('rotation'):
    p=np.array(c.get('pivot',o+s/2)); v=(v-p)@R(c['rotation']).T+p
   v=v[:,[0,2,1]]
   faces=[[0,1,2,3],[5,4,7,6],[4,0,3,7],[1,5,6,2],[4,5,1,0],[3,2,6,7]]
   clr=col(c); shades=[.9,.65,.75,1.05,.7,1.12]
   polys=[[v[j] for j in f] for f in faces]
   colors=[tuple(np.clip(clr*q,0,1)) for q in shades]
   ax.add_collection3d(Poly3DCollection(polys,facecolors=colors,edgecolors=(0.012,.008,.022,.86),linewidths=.24))
fig=plt.figure(figsize=(14,12),dpi=185,facecolor='#0a0b12')
ax=fig.add_subplot(111,projection='3d',facecolor='#111420'); draw(ax)
ax.view_init(elev=12,azim=-90); ax.set_proj_type('ortho'); ax.set_xlim(-24,21); ax.set_ylim(-14,14); ax.set_zlim(-1,50); ax.set_box_aspect((45,28,51)); ax.set_axis_off()
fig.suptitle('THE OATHBOUND REVENANT  /  STANDARD BONE ARCHER',y=.96,fontsize=22,color='#e7d8ff',weight='bold')
fig.text(.5,.05,'A new armoured-revenant rig • layered funerary armour • soul reliquary • recurved oathbow',ha='center',fontsize=11,color='#aaa2bd')
fig.text(.5,.025,'BEDROCK JSON GEOMETRY PREVIEW — NOT AN IN-GAME CLIENT RENDER',ha='center',fontsize=9,color='#787487')
fig.savefig(P/'docs/previews/Bone_Archer_Standard_Revenant_Hero_v2.42.10.png',facecolor=fig.get_facecolor(),bbox_inches='tight')
print(P/'docs/previews/Bone_Archer_Standard_Revenant_Hero_v2.42.10.png')
