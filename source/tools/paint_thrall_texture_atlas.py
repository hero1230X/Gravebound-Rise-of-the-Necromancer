#!/usr/bin/env python3
"""Paint UV-aligned, detailed material atlases for the approved Gravebound Warden rig."""
from __future__ import annotations
import random
from pathlib import Path
from PIL import Image, ImageDraw
BASE=[(181,177,159),(214,207,186),(61,68,77),(22,25,32),(50,32,42),(88,58,40),(123,88,44),(65,177,154),(12,16,22),(111,43,47),(71,73,73),(140,143,139),(78,52,35),(79,51,103),(34,89,86),(12,20,25)]
PALETTES={name:list(BASE) for name in ("standard","spectral","royal","corrupted")}
PALETTES["spectral"][7]=(55,199,207); PALETTES["spectral"][14]=(28,108,122); PALETTES["spectral"][13]=(43,66,119); PALETTES["spectral"][1]=(204,226,221)
PALETTES["royal"][6]=(170,126,48); PALETTES["royal"][7]=(83,175,163); PALETTES["royal"][13]=(75,48,105); PALETTES["royal"][11]=(181,158,103)
PALETTES["corrupted"][0]=(157,148,132); PALETTES["corrupted"][4]=(58,27,34); PALETTES["corrupted"][7]=(75,131,112); PALETTES["corrupted"][9]=(142,43,40); PALETTES["corrupted"][13]=(67,37,65)
BONE={0,1,11}; METAL={2,3,8,10,11}; CLOTH={4,7,13,14}; LEATHER={5,6,12}
def _mix(c,f): return tuple(max(0,min(255,int(v*f))) for v in c)
def make_atlas(style:str)->Image.Image:
 colors=PALETTES[style]; atlas=Image.new("RGBA",(256,256),(0,0,0,255))
 for tile,base in enumerate(colors):
  tx=(tile%4)*64;ty=(tile//4)*64;rng=random.Random(4200+tile*97+sum(map(ord,style)))
  cell=Image.new("RGBA",(64,64),base+(255,));px=cell.load()
  for y in range(64):
   for x in range(64):
    light=1.035-0.0008*x+0.00035*(32-y);n=rng.randint(-8,8)
    px[x,y]=tuple(max(0,min(255,int(v*light)+n)) for v in base)+(255,)
  d=ImageDraw.Draw(cell);hi=_mix(base,1.3);lo=_mix(base,0.68)
  if tile in BONE:
   for x in range(5,64,9):d.line((x,4,x+rng.randint(-2,2),60),fill=hi+(70,),width=1)
   for _ in range(7):
    x=rng.randint(5,58);y=rng.randint(6,55)
    d.line([(x,y),(x+rng.choice([-2,-1,1,2]),y+4),(x+rng.choice([-2,-1,1,2]),y+8)],fill=lo+(85,),width=1)
   for _ in range(24):d.point((rng.randrange(3,61),rng.randrange(3,61)),fill=hi+(90,))
  elif tile in METAL:
   for y in range(5,64,7):d.line((3,y,61,y+rng.choice([-1,0,1])),fill=hi+(55,),width=1)
   for _ in range(18):
    x=rng.randint(4,58);y=rng.randint(4,58);d.line((x,y,x+rng.randint(2,8),y+rng.choice([-1,0,1])),fill=hi+(90,),width=1)
   for x,y in ((8,8),(55,9),(9,55),(55,55)):d.ellipse((x-2,y-2,x+2,y+2),fill=lo+(180,),outline=hi+(145,))
  elif tile in CLOTH:
   for y in range(3,64,4):d.line((2,y,62,y),fill=hi+(45,),width=1)
   for x in range(3,64,5):d.line((x,2,x,62),fill=lo+(45,),width=1)
   d.line((4,6,4,58),fill=hi+(85,),width=1)
   for y in range(10,61,12):
    for x in range(10+(y//12%2)*6,60,18):d.line((x,y,x+3,y),fill=hi+(85,),width=1)
  elif tile in LEATHER:
   for _ in range(26):
    x=rng.randint(3,60);y=rng.randint(3,60);d.line((x,y,x+rng.randint(1,4),y+rng.randint(-2,2)),fill=hi+(55,),width=1)
   for y in (7,56):
    for x in range(9,59,8):d.point((x,y),fill=lo+(175,))
   d.line((5,4,5,60),fill=lo+(80,),width=1)
  else:
   for _ in range(28):
    x=rng.randint(2,61);y=rng.randint(2,61);d.point((x,y),fill=(hi if rng.random()>.5 else lo)+(80,))
  if tile==7 or tile in (9,13,14):
   glow=_mix(base,1.7);d.line((23,16,30,23,24,31,34,40),fill=glow+(130,),width=2);d.line((41,17,36,24,43,31),fill=glow+(95,),width=1);d.ellipse((28,27,36,35),outline=glow+(100,),width=1)
  atlas.alpha_composite(cell,(tx,ty))
 return atlas
def paint(root:Path)->list[Path]:
 folder=root/"textures/entity/remodel_low_tier";folder.mkdir(parents=True,exist_ok=True);out=[]
 for style in ("standard","spectral","royal","corrupted"):
  path=folder/f"skeletal_thrall_{style}.png";make_atlas(style).save(path,optimize=True,compress_level=9);out.append(path)
 return out
if __name__=="__main__":
 import argparse
 p=argparse.ArgumentParser();p.add_argument("--rp",type=Path,required=True);a=p.parse_args()
 for path in paint(a.rp):print(path)
