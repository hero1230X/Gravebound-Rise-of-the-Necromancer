import json, pathlib, numpy as np
from PIL import Image
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
ROOT=pathlib.Path(__file__).resolve().parents[1];RP=ROOT/'src/RP'
UNITS=[('SOUL REAVER','soul_reaver'),('CRYPT CHARIOT','crypt_chariot'),('PLAGUE HIEROPHANT','plague_hierophant'),('ARCHLICH','archlich')]
PALETTE={'soul_reaver':'#9de8e3','crypt_chariot':'#d5b277','plague_hierophant':'#c4d86a','archlich':'#c5a4ff'}
def rotmat(e):
 x,y,z=np.radians(e);Rx=np.array([[1,0,0],[0,np.cos(x),-np.sin(x)],[0,np.sin(x),np.cos(x)]]);Ry=np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]]);Rz=np.array([[np.cos(z),-np.sin(z),0],[np.sin(z),np.cos(z),0],[0,0,1]]);return Rz@Ry@Rx
def color(cube,tex):
 f=cube.get('uv',{}).get('north',{'uv':[0,0],'uv_size':[16,16]});u,v=f['uv'];w,h=f['uv_size'];return np.array(tex.getpixel((int(max(0,min(tex.width-1,u+w/2))),int(max(0,min(tex.height-1,v+h/2)))))[:3],float)/255
def faces(cube,tex):
 o=np.array(cube['origin'],float);s=np.array(cube['size'],float);x0,y0,z0=o;x1,y1,z1=o+s
 v=np.array([[x0,y0,z0],[x1,y0,z0],[x1,y1,z0],[x0,y1,z0],[x0,y0,z1],[x1,y0,z1],[x1,y1,z1],[x0,y1,z1]],float)
 if cube.get('rotation'):p=np.array(cube.get('pivot',o+s/2),float);v=(v-p)@rotmat(cube['rotation']).T+p
 v=v[:,[0,2,1]];idx=[[0,1,2,3],[5,4,7,6],[4,0,3,7],[1,5,6,2],[4,5,1,0],[3,2,6,7]];c=color(cube,tex);shade=[.86,.58,.72,1,.66,1.12]
 return [[v[i] for i in f] for f in idx],[tuple(np.clip(c*q,0,1)) for q in shade]
fig=plt.figure(figsize=(19,14),dpi=170,facecolor='#090d16')
for i,(title,n) in enumerate(UNITS,1):
 ax=fig.add_subplot(2,2,i,projection='3d',facecolor='#111927')
 g=json.loads((RP/f'models/entity/{n}.geo.json').read_text())['minecraft:geometry'][0]
 tex=Image.open(RP/f'textures/entity/{n}_forms/standard.png').convert('RGBA')
 for b in g['bones']:
  for c in b.get('cubes',[]):
   p,fc=faces(c,tex);ax.add_collection3d(Poly3DCollection(p,facecolors=fc,edgecolors=(.01,.012,.025,.88),linewidths=.24))
 ax.view_init(elev=18,azim=-50 if n in ('soul_reaver','crypt_chariot') else -65);ax.set_proj_type('ortho')
 if n=='crypt_chariot': xl=(-20,20);yl=(-47,28);zl=(-3,53)
 elif n=='archlich':xl=(-24,24);yl=(-15,15);zl=(-2,72)
 elif n=='soul_reaver':xl=(-29,29);yl=(-44,26);zl=(-2,60)
 else:xl=(-22,22);yl=(-23,20);zl=(-2,64)
 ax.set_xlim(*xl);ax.set_ylim(*yl);ax.set_zlim(*zl);ax.set_box_aspect((xl[1]-xl[0],yl[1]-yl[0],zl[1]-zl[0]));ax.set_axis_off();ax.set_title(title,fontsize=18,color=PALETTE[n],pad=10,weight='bold')
fig.suptitle('GRAVEBOUND  /  THE SEPULCHRAL HOST\nSoul Reaver • Crypt Chariot • Plague Hierophant • Archlich',fontsize=20,color='#f2f1f9',y=.972,weight='bold')
fig.text(.5,.025,'ACTUAL BEDROCK GEOMETRY JSON + DEDICATED MATERIAL ATLASES  •  STATIC MODEL PREVIEW, NOT A MINECRAFT CLIENT RENDER',ha='center',color='#a3afbd',fontsize=9)
fig.tight_layout(rect=[.01,.05,.99,.92],w_pad=.25,h_pad=.5)
out=ROOT/'docs/previews/Sepulchral_Host_v2.42.13_Preview.png';out.parent.mkdir(parents=True,exist_ok=True);fig.savefig(out,facecolor=fig.get_facecolor(),bbox_inches='tight');print(out)
