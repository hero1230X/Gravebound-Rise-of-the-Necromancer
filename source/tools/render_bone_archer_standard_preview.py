import json, pathlib, numpy as np
from PIL import Image
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
root=pathlib.Path(__file__).resolve().parents[1]/'src/RP'
g=json.loads((root/'models/entity/bone_archer.geo.json').read_text())['minecraft:geometry'][0]
tex=Image.open(root/'textures/entity/bone_archer_forms/standard.png').convert('RGBA')
def rotmat(e):
 x,y,z=np.radians(e); Rx=np.array([[1,0,0],[0,np.cos(x),-np.sin(x)],[0,np.sin(x),np.cos(x)]]); Ry=np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]]); Rz=np.array([[np.cos(z),-np.sin(z),0],[np.sin(z),np.cos(z),0],[0,0,1]]); return Rz@Ry@Rx
def draw(ax):
 for b in g['bones']:
  for c in b.get('cubes',[]):
   o=np.array(c['origin'],float); s=np.array(c['size'],float)
   v=np.array([[o[0],o[1],o[2]],[o[0]+s[0],o[1],o[2]],[o[0]+s[0],o[1]+s[1],o[2]],[o[0],o[1]+s[1],o[2]],[o[0],o[1],o[2]+s[2]],[o[0]+s[0],o[1],o[2]+s[2]],[o[0]+s[0],o[1]+s[1],o[2]+s[2]],[o[0],o[1]+s[1],o[2]+s[2]]],float)
   if 'rotation' in c:
    p=np.array(c.get('pivot',o+s/2),float); v=(v-p)@rotmat(c['rotation']).T+p
   v=v[:,[0,2,1]]; faces=[[0,1,2,3],[5,4,7,6],[4,0,3,7],[1,5,6,2],[4,5,1,0],[3,2,6,7]]
   uv=c.get('uv',[2,2]); col=np.array(tex.getpixel((min(255,uv[0]+16),min(255,uv[1]+16)))[:3])/255
   cols=[np.clip(col*k,0,1) for k in (.9,.58,.72,1.04,.66,1.12)]
   ax.add_collection3d(Poly3DCollection([[v[i] for i in f] for f in faces],facecolors=cols,edgecolors=(.025,.02,.025,.9),linewidths=.35))
fig=plt.figure(figsize=(13,9),dpi=170,facecolor='#11131a')
for i,(title,azim) in enumerate([('FRONT THREE-QUARTER',-65),('FRONT',-90)],1):
 ax=fig.add_subplot(1,2,i,projection='3d',facecolor='#171923'); draw(ax); ax.view_init(elev=15,azim=azim); ax.set_proj_type('ortho'); ax.set_xlim(-26,13); ax.set_ylim(-18,12); ax.set_zlim(-2,45); ax.set_box_aspect((39,30,47)); ax.set_axis_off(); ax.set_title(title,color='#f1e8d7',fontsize=16,pad=4,weight='bold')
fig.suptitle('GRAVEBOUND OATHMARK — BONE ARCHER / STANDARD',color='#eee7db',fontsize=20,weight='bold',y=.96)
fig.text(.5,.025,'Geometry preview from the Bedrock JSON mesh • Not an in-game render',ha='center',color='#a9a2a0',fontsize=10)
fig.tight_layout(rect=[0,.05,1,.92],w_pad=.1)
out=pathlib.Path('/mnt/data/gravebound/Bone_Archer_Standard_v2.42.9_Preview.png'); fig.savefig(out,facecolor=fig.get_facecolor(),bbox_inches='tight'); print(out)
