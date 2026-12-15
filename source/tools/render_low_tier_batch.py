import json, pathlib, numpy as np
from PIL import Image
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
ROOT=pathlib.Path(__file__).resolve().parents[1]; RP=ROOT/'src/RP'
ENTITIES=['skeletal_thrall','crypt_stalker','crypt_guardian']
def rotmat(e):
 x,y,z=np.radians(e); Rx=np.array([[1,0,0],[0,np.cos(x),-np.sin(x)],[0,np.sin(x),np.cos(x)]]); Ry=np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]]); Rz=np.array([[np.cos(z),-np.sin(z),0],[np.sin(z),np.cos(z),0],[0,0,1]]); return Rz@Ry@Rx
def draw(ax,g,tex):
 for b in g['bones']:
  for c in b.get('cubes',[]):
   o=np.array(c['origin'],float); s=np.array(c['size'],float)
   v=np.array([[o[0],o[1],o[2]],[o[0]+s[0],o[1],o[2]],[o[0]+s[0],o[1]+s[1],o[2]],[o[0],o[1]+s[1],o[2]],[o[0],o[1],o[2]+s[2]],[o[0]+s[0],o[1],o[2]+s[2]],[o[0]+s[0],o[1]+s[1],o[2]+s[2]],[o[0],o[1]+s[1],o[2]+s[2]]],float)
   if 'rotation' in c:
    p=np.array(c.get('pivot',o+s/2),float); v=(v-p)@rotmat(c['rotation']).T+p
   v=v[:,[0,2,1]]; faces=[[0,1,2,3],[5,4,7,6],[4,0,3,7],[1,5,6,2],[4,5,1,0],[3,2,6,7]]
   uv=c.get('uv',[2,2]); col=np.array(tex.getpixel((min(255,uv[0]+18),min(255,uv[1]+18)))[:3])/255
   cols=[np.clip(col*k,0,1) for k in (.9,.58,.72,1.04,.66,1.12)]
   ax.add_collection3d(Poly3DCollection([[v[i] for i in f] for f in faces],facecolors=cols,edgecolors=(.025,.02,.025,.88),linewidths=.32))
fig=plt.figure(figsize=(15,8),dpi=170,facecolor='#10131a')
for i,e in enumerate(ENTITIES,1):
 g=json.loads((RP/'models/entity'/f'{e}.geo.json').read_text())['minecraft:geometry'][0]
 tex=Image.open(RP/'textures/entity/remodel_low_tier'/f'{e}_standard.png').convert('RGBA')
 ax=fig.add_subplot(1,3,i,projection='3d',facecolor='#171b25'); draw(ax,g,tex); ax.view_init(elev=13,azim=-62); ax.set_proj_type('ortho'); ax.set_xlim(-16,16); ax.set_ylim(-20,20); ax.set_zlim(-1,44); ax.set_box_aspect((32,40,45)); ax.set_axis_off(); ax.set_title(e.replace('_',' ').upper(),color='#eee6d7',fontsize=15,pad=10,weight='bold')
fig.suptitle('GRAVEBOUND — LOW-TIER REMODEL / FIRST BATCH',color='#eee6d7',fontsize=20,weight='bold',y=.96)
fig.text(.5,.025,'Rendered from the rebuilt Bedrock geometry and texture atlases • Not an in-game render',ha='center',color='#aaa5a0',fontsize=10)
fig.tight_layout(rect=[0,.05,1,.9],w_pad=.1)
out=ROOT/'docs/previews/Low_Tier_Remodel_Batch_v2.42.14.png'; out.parent.mkdir(parents=True,exist_ok=True); fig.savefig(out,facecolor=fig.get_facecolor(),bbox_inches='tight'); print(out)
