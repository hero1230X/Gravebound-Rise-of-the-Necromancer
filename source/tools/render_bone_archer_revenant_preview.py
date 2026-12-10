import json, pathlib, math
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

PROJECT=pathlib.Path(__file__).resolve().parents[1]
RP=PROJECT/'src/RP'

def rotmat(euler):
    x,y,z=np.radians(euler)
    Rx=np.array([[1,0,0],[0,np.cos(x),-np.sin(x)],[0,np.sin(x),np.cos(x)]])
    Ry=np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]])
    Rz=np.array([[np.cos(z),-np.sin(z),0],[np.sin(z),np.cos(z),0],[0,0,1]])
    return Rz@Ry@Rx

def sample_color(cube, tex):
    uv=cube.get('uv',{})
    if isinstance(uv,dict):
        face=uv.get('north') or next(iter(uv.values()))
        u,v=face.get('uv',[0,0]); uw,vh=face.get('uv_size',[16,16])
        x=int(max(0,min(tex.width-1,u+uw/2))); y=int(max(0,min(tex.height-1,v+vh/2)))
    else:
        u,v=uv; x=int(max(0,min(tex.width-1,u+16))); y=int(max(0,min(tex.height-1,v+16)))
    return np.array(tex.getpixel((x,y))[:3],dtype=float)/255

def cube_faces(cube,tex):
    o=np.array(cube['origin'],float); s=np.array(cube['size'],float)
    x0,y0,z0=o; x1,y1,z1=o+s
    v=np.array([[x0,y0,z0],[x1,y0,z0],[x1,y1,z0],[x0,y1,z0],
                [x0,y0,z1],[x1,y0,z1],[x1,y1,z1],[x0,y1,z1]],float)
    if cube.get('rotation'):
        p=np.array(cube.get('pivot',o+s/2),float); R=rotmat(cube['rotation']); v=(v-p)@R.T+p
    # Plot as X / Z / Y; Minecraft front (-Z) is toward the viewer.
    v=v[:,[0,2,1]]
    indices=[[0,1,2,3],[5,4,7,6],[4,0,3,7],[1,5,6,2],[4,5,1,0],[3,2,6,7]]
    color=sample_color(cube,tex)
    shades=[0.86,0.58,0.72,1.0,0.66,1.12]
    polys=[[v[i] for i in f] for f in indices]
    cols=[tuple(np.clip(color*q,0,1)) for q in shades]
    return polys,cols

def draw(ax,geo,tex):
    for bone in geo['bones']:
        for cube in bone.get('cubes',[]):
            polys,cols=cube_faces(cube,tex)
            ax.add_collection3d(Poly3DCollection(polys,facecolors=cols,edgecolors=(0.015,0.012,0.025,0.88),linewidths=0.28))

def get_geo(style,stage='ascendant'):
    if style=='standard':
        return json.loads((RP/'models/entity/bone_archer.geo.json').read_text())['minecraft:geometry'][0]
    file=json.loads((RP/'models/entity/bone_archer_evolution.geo.json').read_text())['minecraft:geometry']
    key=(style,stage)
    idx={('spectral','ascendant'):1,('royal','ascendant'):2,('corrupted','ascendant'):3,
         ('spectral','exalted'):4,('royal','exalted'):5,('corrupted','exalted'):6}[key]
    return file[idx]

items=[('STANDARD','standard','standard','standard'),('SPECTRAL','spectral','spectral','ascendant'),('ROYAL','royal','royal','ascendant'),('CORRUPTED','corrupted','corrupted','ascendant')]
fig=plt.figure(figsize=(17,11),dpi=170,facecolor='#0b0c13')
for i,(title,style,texture,stage) in enumerate(items,1):
    ax=fig.add_subplot(2,2,i,projection='3d',facecolor='#131522')
    tex=Image.open(RP/f'textures/entity/bone_archer_forms/{texture}.png').convert('RGBA')
    geo=get_geo(style,stage)
    draw(ax,geo,tex)
    ax.view_init(elev=13,azim=-72); ax.set_proj_type('ortho')
    xlim=(-25,24) if style in ('spectral','corrupted') else (-23,21)
    ax.set_xlim(*xlim); ax.set_ylim(-14,15); ax.set_zlim(-1,49)
    ax.set_box_aspect((xlim[1]-xlim[0],29,50)); ax.set_axis_off()
    ax.set_title(title,fontsize=21,color={'standard':'#c9a5ff','spectral':'#78eaff','royal':'#e4c17a','corrupted':'#ff667f'}[style],pad=8,weight='bold')
fig.suptitle('GRAVEBOUND  /  BONE ARCHER — THE REVENANT LINE\nFresh Bedrock cuboid geometry • armoured undead identity • four distinct silhouettes',fontsize=18,color='#f0e9ff',y=.975,weight='bold')
fig.text(.5,.025,'GEOMETRY PREVIEW FROM THE ACTUAL BEDROCK JSON MESHES  •  NOT A MINECRAFT CLIENT RENDER',ha='center',color='#9b95ab',fontsize=9)
fig.tight_layout(rect=[0.01,0.05,0.99,0.92],w_pad=0.3,h_pad=0.8)
out=PROJECT/'docs/previews/Bone_Archer_Revenant_Line_v2.42.10_Preview.png'
out.parent.mkdir(parents=True,exist_ok=True)
fig.savefig(out,facecolor=fig.get_facecolor(),bbox_inches='tight')
print(out)
