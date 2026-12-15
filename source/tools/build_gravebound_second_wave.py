from __future__ import annotations
import json, math, random
from pathlib import Path
from PIL import Image, ImageDraw

ROOT=Path(__file__).resolve().parents[1]
BP=ROOT/'src/BP'; RP=ROOT/'src/RP'
GEO=RP/'models/entity'; CLIENT=RP/'entity'; TEX=RP/'textures/entity'

# Four visually unrelated archetypes. Palettes are material atlases, not whole-model tints.
PALETTES={
 'soul_reaver': {
  'standard':[(13,17,26),(33,39,53),(65,72,89),(147,120,75),(196,189,170),(37,25,36),(60,220,218),(79,43,45),(92,109,131),(53,26,43),(92,167,164),(221,215,198),(26,23,34),(91,60,54),(177,143,91),(19,24,32)],
  'spectral':[(10,25,38),(25,53,69),(42,91,112),(112,179,181),(198,224,214),(18,49,58),(72,247,230),(43,74,83),(60,149,166),(19,83,88),(75,218,208),(224,244,229),(14,39,51),(50,98,103),(138,217,201),(12,33,44)],
  'royal':[(24,17,34),(53,34,65),(89,57,103),(207,168,94),(215,204,181),(47,22,54),(91,226,220),(72,42,42),(144,104,170),(72,32,71),(123,183,184),(237,221,189),(36,18,48),(95,63,72),(235,195,119),(35,24,49)],
  'corrupted':[(25,13,27),(61,25,42),(101,37,62),(159,83,64),(172,139,119),(48,17,34),(255,62,101),(83,34,41),(158,51,78),(126,15,58),(205,65,106),(208,163,150),(44,12,31),(102,41,49),(216,125,76),(30,14,28)]},
 'crypt_chariot': {
  'standard':[(12,17,24),(31,39,49),(58,68,79),(154,125,79),(188,181,164),(41,31,29),(81,202,190),(72,53,42),(103,115,123),(40,53,61),(113,160,151),(218,211,187),(22,27,35),(93,72,52),(193,159,95),(17,23,29)],
  'spectral':[(11,25,35),(25,55,68),(49,100,113),(114,174,177),(197,222,211),(23,48,57),(66,240,220),(45,73,75),(68,150,158),(27,82,89),(88,211,194),(222,242,225),(16,39,48),(60,102,99),(151,208,182),(14,31,40)],
  'royal':[(25,19,32),(53,40,62),(91,68,101),(215,178,104),(218,204,172),(48,28,46),(96,220,204),(86,58,42),(145,112,147),(79,38,58),(145,180,164),(236,222,187),(36,25,39),(111,78,64),(230,191,116),(32,24,33)],
  'corrupted':[(26,15,23),(59,30,38),(99,44,51),(164,87,52),(167,137,113),(53,24,28),(240,71,76),(81,44,33),(153,63,58),(131,24,50),(193,78,77),(203,164,142),(44,17,25),(105,51,40),(216,131,69),(30,17,23)]},
 'plague_hierophant': {
  'standard':[(18,24,21),(38,51,39),(72,91,54),(156,151,86),(184,181,144),(37,48,39),(164,226,80),(91,77,52),(107,126,71),(64,85,40),(160,196,76),(212,211,167),(27,37,29),(88,91,53),(190,166,92),(20,30,23)],
  'spectral':[(13,30,34),(25,66,67),(46,112,94),(101,190,125),(185,222,175),(20,56,51),(124,255,163),(52,87,60),(64,161,114),(25,100,74),(102,228,150),(219,242,198),(15,46,43),(51,114,77),(163,222,133),(14,34,35)],
  'royal':[(31,24,27),(67,48,44),(109,77,54),(207,171,93),(213,197,156),(60,38,31),(185,230,93),(98,74,48),(151,119,71),(91,65,36),(178,195,91),(236,219,176),(42,33,29),(115,84,50),(228,188,105),(35,28,27)],
  'corrupted':[(27,16,23),(65,29,39),(111,38,53),(183,89,58),(170,134,112),(57,23,35),(255,82,71),(96,40,35),(170,66,63),(137,22,48),(222,89,71),(211,160,139),(47,16,27),(115,45,40),(229,137,75),(33,17,23)]},
 'archlich': {
  'standard':[(13,15,31),(31,32,62),(60,57,104),(160,127,206),(195,185,220),(40,23,69),(172,111,255),(63,43,68),(112,90,165),(64,31,100),(151,121,222),(220,211,239),(23,19,49),(91,63,111),(205,167,239),(16,17,36)],
  'spectral':[(10,27,44),(22,58,87),(42,98,137),(102,173,208),(197,225,238),(18,47,75),(83,223,255),(43,74,95),(65,151,198),(19,76,118),(88,210,245),(218,239,246),(13,38,66),(47,91,129),(153,214,238),(12,31,52)],
  'royal':[(30,17,48),(63,34,95),(102,57,151),(218,177,105),(224,207,178),(55,23,77),(207,143,255),(80,41,65),(163,111,205),(96,34,119),(182,143,231),(242,223,191),(41,18,68),(113,59,128),(244,198,123),(38,21,55)],
  'corrupted':[(27,12,35),(64,20,63),(110,30,96),(182,68,128),(182,134,169),(57,16,64),(255,60,177),(78,31,67),(174,51,142),(136,16,97),(218,64,178),(218,160,205),(47,11,54),(112,35,99),(227,115,174),(32,14,41)]}
}
STYLES=('standard','spectral','royal','corrupted')
EVOS=(('standard','standard'),('spectral','ascendant'),('royal','ascendant'),('corrupted','ascendant'),('spectral','exalted'),('royal','exalted'),('corrupted','exalted'))

class Geo:
 def __init__(self, ident):
  self.ident=ident; self.bones=[]; self.by={}
 def bone(self,n,p=(0,0,0),parent='root'):
  b={'name':n,'pivot':[round(float(x),3) for x in p],'cubes':[]}
  if parent:b['parent']=parent
  self.bones.append(b);self.by[n]=b
 def cube(self,b,o,s,mat,rot=None,pivot=None,inflate=0):
  x=(mat%4)*64+5; y=(mat//4)*64+5
  uv={f:{'uv':[x,y],'uv_size':[54,54]} for f in ('north','south','east','west','up','down')}
  c={'origin':[round(float(v),3) for v in o],'size':[round(float(v),3) for v in s],'uv':uv}
  if rot is not None:c.update(rotation=[round(float(v),3) for v in rot],pivot=[round(float(v),3) for v in (pivot or [o[i]+s[i]/2 for i in range(3)])])
  if inflate:c['inflate']=inflate
  self.by[b]['cubes'].append(c)
 def rod(self,b,a,c,w,d,mat):
  ax,ay,az=a;bx,by,bz=c;dx=bx-ax;dy=by-ay;dz=bz-az
  L=max(0.01,math.sqrt(dx*dx+dy*dy+dz*dz));cx=(ax+bx)/2;cy=(ay+by)/2;cz=(az+bz)/2
  beta=math.degrees(math.asin(max(-1,min(1,dz/L))));alpha=math.degrees(math.atan2(-dx,dy))
  self.cube(b,[cx-w/2,cy-L/2,cz-d/2],[w,L,d],mat,[beta,0,alpha],[cx,cy,cz])
 def result(self,style,stage,height=5.8,width=5.8):
  return {'description':{'identifier':self.ident,'texture_width':256,'texture_height':256,'visible_bounds_width':width,'visible_bounds_height':height,'visible_bounds_offset':[0,1.25,0]},'bones':self.bones}

def atlas(sp,style,path):
 palette=PALETTES[sp][style]; im=Image.new('RGBA',(256,256),(0,0,0,255)); d=ImageDraw.Draw(im); rng=random.Random(sp+style)
 for i,col in enumerate(palette):
  x=(i%4)*64;y=(i//4)*64;d.rectangle((x,y,x+63,y+63),fill=(*col,255))
  for _ in range(460):
   xx=rng.randint(x+2,x+61); yy=rng.randint(y+2,y+61); k=rng.choice((-22,-14,-7,8,13,21)); d.point((xx,yy),fill=tuple(max(0,min(255,v+k)) for v in col)+(255,))
  if i in (0,1,2,3,8,9,10,11,13,14):
   d.line((x+4,y+4,x+59,y+4),fill=tuple(min(255,v+45) for v in col)+(255,),width=2)
   for px,py in ((10,12),(52,15),(13,52),(50,48)):d.ellipse((x+px-2,y+py-2,x+px+2,y+py+2),fill=tuple(min(255,v+60) for v in col)+(255,))
  if i in (5,7,12):
   for yy in range(y+7,y+60,8):d.line((x+3,yy,x+60,yy),fill=tuple(min(255,v+18) for v in col)+(255,),width=1)
  if i==6:
   d.ellipse((x+12,y+12,x+52,y+52),outline=tuple(min(255,v+45) for v in col)+(255,),width=3);d.ellipse((x+22,y+22,x+42,y+42),outline=(245,255,245,255),width=2)
 path.parent.mkdir(parents=True,exist_ok=True);im.save(path)

def design_soul_reaver(style,stage,ident):
 g=Geo(ident);g.bone('root',(0,0,0),None)
 # Single mounted revenant, different from the lance cavalry: a forward-leaning reaper with a torn mantle and hooked scythe.
 for n,p,par in [('steed_body',(0,12,1),'root'),('steed_neck',(0,17,-8),'steed_body'),('steed_head',(0,24,-15),'steed_neck'),('steed_mane',(0,22,-9),'steed_neck'),('steed_tail',(0,13,12),'steed_body'),('fore_l',(-4,11,-7),'steed_body'),('fore_r',(4,11,-7),'steed_body'),('hind_l',(-4,11,8),'steed_body'),('hind_r',(4,11,8),'steed_body'),('barding',(0,13,1),'steed_body'),('saddle',(0,18,1),'steed_body'),('rider_hips',(0,21,1),'root'),('rider_torso',(0,28,1),'rider_hips'),('rider_helm',(0,39,-1),'rider_torso'),('mantle',(0,28,5),'rider_torso'),('left_arm',(-6,29,0),'rider_torso'),('right_arm',(6,29,0),'rider_torso'),('scythe',(7,29,-3),'right_arm'),('relic_chain',(-8,25,1),'left_arm'),('soul_reliquary',(-10,18,1),'left_arm')]:g.bone(n,p,par)
 metal=0 if style!='spectral' else 1; plate=2 if style=='royal' else (1 if style=='spectral' else 13); trim=3 if style=='royal' else 8; soul=6; bone=4; cloth=5; accent=9 if style=='corrupted' else (10 if style=='spectral' else 14 if style=='royal' else 8)
 # Horse has a leaner ribbed flank and narrow skull-like head.
 g.cube('steed_body',[-6.3,8,-15],[12.6,10,32],metal);g.cube('steed_body',[-6.5,12,-13],[13,5,24],plate);g.cube('steed_body',[-6.6,10,-15],[13.2,7,8],metal);g.cube('steed_body',[-6.3,10,4],[12.6,7,10],metal)
 g.cube('steed_neck',[-4.1,12,-27],[8.2,16,13],metal,[-18,0,0],[0,19,-20]);g.cube('steed_neck',[-4,17,-26],[8,7,8],plate,[-18,0,0],[0,21,-22]);g.cube('steed_head',[-3.3,18,-36],[6.6,8,10],plate);g.cube('steed_head',[-3,16,-41],[6,4,8],metal);g.cube('steed_head',[-3.2,22,-38],[6.4,2,3],trim);g.cube('steed_head',[-2.7,21,-42],[1.4,1,1],soul);g.cube('steed_head',[1.3,21,-42],[1.4,1,1],soul)
 for s in (-1,1):g.rod('steed_head',(s*2.1,24,-34),(s*3.5,32,-34),1.0,1.1,bone if style!='corrupted' else accent)
 g.cube('steed_mane',[-4.2,21,-27],[8.4,4,17],cloth)
 for i in range(8):g.cube('steed_mane',[-4+i,17,-29-i*.25],[.65,13,1.2],accent,[-12,0,(i-4)*2],[-4+i,23,-28-i*.25])
 g.cube('steed_tail',[-1,4,12],[2,11,2],cloth,[0,0,-16],[0,13,12])
 for n,s,z in [('fore_l',-1,-11),('fore_r',1,-11),('hind_l',-1,11),('hind_r',1,11)]:
  x=s*4.1;g.cube(n,[x-1.15,.5,z-1.4],[2.3,10.8,2.8],metal,[0,0,s*3],[x,9,z]);g.cube(n,[x-1.6,1,z-2],[3.2,2,4],trim)
 # Dark barding and bone-rib inlays.
 g.cube('barding',[-6.7,11,-7],[13.4,6,17],plate);g.cube('barding',[-7,13,-9],[14,2,11],trim);g.cube('barding',[-6,9,-3],[12,3,13],metal)
 for s in (-1,1):
  for z in (-5,0,5):g.rod('barding',(s*5.6,10,z),(s*6.6,17,z-1),.9,.8,bone)
 g.cube('saddle',[-6,17,-5],[12,3,13],trim);g.cube('saddle',[-6.4,15.8,-4],[12.8,1.2,11],cloth)
 # Rider has a hunched silhouette and hanging mantle instead of cavalry's shield/lance posture.
 g.cube('rider_hips',[-3.3,20,-3],[6.6,5,8],metal);g.cube('rider_torso',[-5,25,-4],[10,12,7],metal,[10,0,0],[0,31,-1]);g.cube('rider_torso',[-5.4,29,-6],[10.8,6,3],plate);g.cube('rider_torso',[-2,29,-7.6],[4,4,1.1],soul)
 g.cube('rider_helm',[-4.4,35,-4],[8.8,9,7],metal);g.cube('rider_helm',[-4.8,38,-6],[9.6,2,2],trim);g.cube('rider_helm',[-3,36,-7.5],[6,1.2,1],bone);g.rod('rider_helm',(-3,42,-1),(-7,47,2),1.4,1.2,bone);g.rod('rider_helm',(3,42,-1),(7,47,2),1.4,1.2,bone)
 g.cube('mantle',[-7,23,3.7],[14,17,1.1],cloth);g.cube('mantle',[-9,10,4],[6,15,.8],cloth,[0,0,-13],[-6,22,4]);g.cube('mantle',[3,8,4],[6,17,.8],cloth,[0,0,13],[6,22,4]);g.rod('mantle',(-7,15,5),(-13,5,7),1,.7,accent);g.rod('mantle',(7,15,5),(13,4,7),1,.7,accent)
 g.cube('left_arm',[-9,25,-2],[4,8,5],plate,[0,0,-18],[-7,29,-1]);g.cube('right_arm',[5,26,-3],[4,8,5],metal,[0,0,14],[7,30,-1])
 # Long, crescent scythe is the unmistakable focal silhouette.
 g.rod('scythe',(7,22,-4),(10,42,-7),1.4,1.4,metal);g.rod('scythe',(10,41,-7),(15,49,-8),1.2,1.0,trim);g.rod('scythe',(15,49,-8),(21,50,-7),.9,.9,bone);g.rod('scythe',(21,50,-7),(24,45,-6),.75,.8,bone);g.rod('scythe',(24,45,-6),(22,40,-5),.65,.8,bone);g.rod('scythe',(15,49,-8),(22,55,-8),1.15,1.0,trim);g.rod('scythe',(22,55,-8),(29,52,-7),1.0,.9,bone);g.rod('scythe',(29,52,-7),(31,47,-6),.85,.8,bone);g.rod('scythe',(31,47,-6),(28,43,-6),.7,.8,bone);g.cube('scythe',[8,25,-5],[2,3,2],soul);g.cube('rider_torso',[-4,31,-8],[8,2,1],bone);g.cube('rider_torso',[-3.4,28,-8],[6.8,1.2,1],bone)
 g.rod('relic_chain',(-7,26,0),(-11,19,1),.55,.55,trim);g.cube('soul_reliquary',[-12,16,-1],[4,5,4],metal);g.cube('soul_reliquary',[-11,17,-2],[2,2,1],soul)
 if style=='spectral':
  for s in (-1,1):g.rod('mantle',(s*5,31,4),(s*13,39,6),1.3,.8,10);g.rod('mantle',(s*13,39,6),(s*17,32,7),.9,.7,6)
 if style=='royal':
  g.rod('rider_helm',(-5,43,0),(-9,52,2),1.2,1.1,14);g.rod('rider_helm',(5,43,0),(9,52,2),1.2,1.1,14);g.cube('barding',[-7,17,-4],[14,2,11],14)
 if style=='corrupted':
  g.rod('steed_head',(-2,24,-34),(-7,32,-38),1.4,1.4,9);g.rod('scythe',(11,39,-7),(19,47,-9),1.4,1.1,9);g.cube('rider_torso',[3,26,-6],[3,10,2],12,[0,0,18],[4,31,-5])
 if stage in ('ascendant','exalted','champion','legendary'):
  g.cube('soul_reliquary',[-13,20,-1],[6,6,5],accent);g.rod('rider_torso',(-5,33,-3),(-9,38,-5),1,1,trim)
 if stage in ('exalted','legendary'):
  g.rod('rider_helm',(-3,44,-1),(-8,55,1),1.2,1.2,accent);g.rod('rider_helm',(3,44,-1),(8,55,1),1.2,1.2,accent);g.cube('rider_torso',[-2,27,-8.5],[4,8,1],soul)
 return g.result(style,stage,6.1,6.0)

def design_crypt_chariot(style,stage,ident):
 g=Geo(ident);g.bone('root',(0,0,0),None)
 for n,p,par in [
  ('steed_l_body',(-8,11,-12),'root'),('steed_l_neck',(-8,16,-20),'steed_l_body'),('steed_l_head',(-8,24,-26),'steed_l_neck'),('steed_l_mane',(-8,21,-20),'steed_l_neck'),('steed_l_tail',(-8,12,-1),'steed_l_body'),('steed_l_front_near',(-11,10,-18),'steed_l_body'),('steed_l_front_far',(-5,10,-18),'steed_l_body'),('steed_l_rear_near',(-11,10,-5),'steed_l_body'),('steed_l_rear_far',(-5,10,-5),'steed_l_body'),
  ('steed_r_body',(8,11,-12),'root'),('steed_r_neck',(8,16,-20),'steed_r_body'),('steed_r_head',(8,24,-26),'steed_r_neck'),('steed_r_mane',(8,21,-20),'steed_r_neck'),('steed_r_tail',(8,12,-1),'steed_r_body'),('steed_r_front_near',(5,10,-18),'steed_r_body'),('steed_r_front_far',(11,10,-18),'steed_r_body'),('steed_r_rear_near',(5,10,-5),'steed_r_body'),('steed_r_rear_far',(11,10,-5),'steed_r_body'),
  ('harness',(0,13,-8),'root'),('reins',(0,18,-3),'harness'),('axle',(0,12,8),'root'),('wheel_l',(-11,12,8),'axle'),('wheel_r',(11,12,8),'axle'),('chariot_floor',(0,14,8),'root'),('chariot_coffin',(0,20,10),'chariot_floor'),('rear_gate',(0,24,19),'chariot_coffin'),('front_plow',(0,15,-1),'chariot_floor'),('launcher',(0,27,7),'chariot_coffin'),('launcher_arm',(0,30,4),'launcher'),('driver',(0,25,12),'chariot_floor'),('driver_hood',(0,35,10),'driver'),('banner',(0,27,19),'rear_gate'),('sigil',(0,38,7),'root')]:g.bone(n,p,par)
 m=0 if style!='spectral' else 1; p=2 if style=='royal' else (1 if style=='spectral' else 13); t=3 if style=='royal' else 8; soul=6; bone=4; cloth=5; accent=9 if style=='corrupted' else 10 if style=='spectral' else 14 if style=='royal' else 8
 # Paired draft horses, each visibly distinct from rider mounts: broad pulling shoulders and yoked heads.
 for side in ('l','r'):
  x=-8 if side=='l' else 8
  g.cube(f'steed_{side}_body',[x-4.5,7,-24],[9,10,24],2);g.cube(f'steed_{side}_body',[x-4.7,11,-23],[9.4,4,18],1);g.cube(f'steed_{side}_body',[x-4.8,9,-16],[9.6,7,8],8)
  g.cube(f'steed_{side}_neck',[x-3,11,-31],[6,14,9],2,[-13,0,0],[x,18,-29]);g.cube(f'steed_{side}_neck',[x-3.2,15,-32],[6.4,6,5],8,[-13,0,0],[x,18,-29]);g.cube(f'steed_{side}_head',[x-3,18,-38],[6,8,9],2);g.cube(f'steed_{side}_head',[x-2.6,16,-43],[5.2,3,8],1);g.cube(f'steed_{side}_head',[x-2.2,16,-49],[4.4,2.5,7],bone);g.cube(f'steed_{side}_head',[x-2,21,-39],[4,1.2,2],t);g.cube(f'steed_{side}_head',[x-2,21,-44],[1.1,1.1,1],soul);g.cube(f'steed_{side}_head',[x+1,21,-44],[1.1,1.1,1],soul);g.rod(f'steed_{side}_head',(x-2,15,-46),(x-2,14,-49),.45,.45,t);g.rod(f'steed_{side}_head',(x+2,15,-46),(x+2,14,-49),.45,.45,t)
  g.cube(f'steed_{side}_mane',[x-3.3,20,-32],[6.6,4,15],cloth)
  for i in range(5):g.cube(f'steed_{side}_mane',[x-3+i*1.1,17,-33-i*.4],[.75,9,1.1],accent)
  g.cube(f'steed_{side}_tail',[x-1,5,-1],[2,8,2],cloth,[0,0,-12],[x,12,-1])
  for bname,z,dx in ((f'steed_{side}_front_near',-19,2.7),(f'steed_{side}_front_far',-19,-2.7),(f'steed_{side}_rear_near',-5,2.7),(f'steed_{side}_rear_far',-5,-2.7)):
   lx=x+dx;g.cube(bname,[lx-.9,.5,z-1],[1.8,10,2],m);g.cube(bname,[lx-1.2,1,z-2],[2.4,2,3],t);g.cube(bname,[lx-.85,7,z-1.2],[1.7,3,2.4],p)
  g.cube(f'steed_{side}_body',[x-4.6,10,-15],[9.2,4,7],t);g.cube(f'steed_{side}_body',[x-3.8,9,-19],[7.6,7,5],8)
 # Wide neck yoke and reinforced chains joining the pair to the carriage.
 g.cube('harness',[-12,12,-13],[24,3,5],t);g.cube('harness',[-11,10,-14],[22,2,3],m)
 for side in (-1,1):g.rod('reins',(side*7,15,-12),(side*9,20,6),.6,.6,accent);g.rod('harness',(side*8,13,-12),(side*8,19,0),1,1,bone)
 # Chariot: coffin-like armoured carriage, side rails, two giant spoked wheels.
 g.cube('chariot_floor',[-10,10,0],[20,5,18],m);g.cube('chariot_floor',[-11,13,-1],[22,2,18],p);g.cube('chariot_floor',[-12,11,0],[24,2,18],t)
 g.cube('chariot_coffin',[-9,15,1],[18,13,17],m);g.cube('chariot_coffin',[-10,19,0],[20,6,18],p);g.cube('chariot_coffin',[-11,17,-1],[22,2,20],t)
 for side in (-1,1):
  g.cube('chariot_coffin',[side*8-2,16,0],[4,12,17],p,[0,0,side*7],[side*8,21,8]);g.rod('chariot_coffin',(side*9,27,0),(side*10,32,3),1.3,1.3,bone)
  wb='wheel_l' if side<0 else 'wheel_r'; x=side*11
  g.cube(wb,[x-1,2,1],[2,20,2],m)
  radius=11.2
  for i in range(12):
   a=math.radians(i*30);b=math.radians((i+1)*30)
   pa=(x,12+radius*math.cos(a),8+radius*math.sin(a));pb=(x,12+radius*math.cos(b),8+radius*math.sin(b))
   g.rod(wb,pa,pb,1.45,1.45,t)
   if i%2==0:g.rod(wb,(x,12,8),pa,1.0,1.0,bone)
  g.cube(wb,[x-1.6,10,6],[3.2,4,4],accent);g.cube(wb,[x-1.8,11,7],[3.6,2,2],soul)
 g.cube('rear_gate',[-9,24,17],[18,9,3],p);g.cube('rear_gate',[-10,26,19],[20,2,2],t)
 # Front plow and mounted necrotic ballista/cannon.
 g.rod('front_plow',(-8,13,0),(0,8,-7),1.5,1.4,bone);g.rod('front_plow',(8,13,0),(0,8,-7),1.5,1.4,bone);g.cube('front_plow',[-2,8,-8],[4,5,3],accent)
 g.cube('launcher',[-5,25,-1],[10,5,10],t);g.cube('launcher',[-4,27,-3],[8,3,10],m);g.rod('launcher_arm',(0,27,-2),(0,39,-17),2,2,m);g.rod('launcher_arm',(-5,35,-13),(5,35,-13),1.2,1.2,bone);g.cube('launcher_arm',[-2,38,-18],[4,4,4],soul)
 for side in (-1,1):g.rod('launcher_arm',(side*2,38,-17),(side*7,43,-20),.8,.8,accent)
 g.cube('driver',[-4,22,9],[8,9,5],m);g.cube('driver',[-4.5,25,6],[9,4,2],p);g.cube('driver_hood',[-3.7,31,7],[7.4,7,6],cloth);g.cube('driver_hood',[-3.2,33,5],[6.4,2,2],t);g.cube('driver_hood',[-2,32,4],[4,1,1],soul)
 g.cube('banner',[-.6,25,19],[1.2,15,.8],t);g.cube('banner',[-6,25,20],[12,12,.5],cloth);g.rod('banner',(-6,37,20),(0,42,20),.8,.8,accent);g.rod('banner',(0,42,20),(6,37,20),.8,.8,accent)
 g.rod('sigil',(-7,36,5),(0,43,5),1,1,t);g.rod('sigil',(0,43,5),(7,36,5),1,1,t);g.cube('sigil',[-1.5,37,3],[3,4,2],soul)
 if style=='spectral':
  for side in (-1,1):g.rod('chariot_coffin',(side*9,18,4),(side*15,25,8),1.1,.9,10);g.rod('rear_gate',(side*8,28,18),(side*13,35,20),1,.8,6)
 if style=='royal':
  g.rod('sigil',(-4,42,4),(-8,50,4),1,1,14);g.rod('sigil',(4,42,4),(8,50,4),1,1,14)
 if style=='corrupted':
  g.rod('front_plow',(-8,10,-4),(-14,3,-10),1.3,1.2,9);g.rod('front_plow',(8,10,-4),(14,3,-10),1.3,1.2,9);g.cube('chariot_coffin',[-11,14,3],[22,3,14],12)
 if stage in ('ascendant','exalted','champion','legendary'):
  for side in (-1,1):g.rod('rear_gate',(side*7,31,19),(side*11,39,22),1.1,1.0,accent)
 if stage in ('exalted','legendary'):
  g.cube('launcher_arm',[-3,39,-19],[6,6,3],soul);g.rod('sigil',(-9,39,4),(0,52,4),1,1,accent);g.rod('sigil',(0,52,4),(9,39,4),1,1,accent)
 return g.result(style,stage,6.1,7.0)

def design_plague_hierophant(style,stage,ident):
 g=Geo(ident);g.bone('root',(0,0,0),None)
 for n,p,par in [('robe',(0,22,0),'root'),('torso',(0,29,-1),'robe'),('hood',(0,40,-1),'torso'),('mask',(0,37,-5),'hood'),('beak',(0,35,-7),'mask'),('mantle_l',(-7,31,0),'torso'),('mantle_r',(7,31,0),'torso'),('left_arm',(-7,28,0),'torso'),('right_arm',(7,28,0),'torso'),('plague_staff',(8,24,-3),'right_arm'),('censer_chain',(-8,24,0),'left_arm'),('censer',(-11,13,0),'censer_chain'),('bell_l',(-7,34,1),'mantle_l'),('bell_r',(7,34,1),'mantle_r'),('satchel',(-6,19,3),'robe'),('halo',(0,47,1),'root'),('cloud',(0,30,4),'root')]:g.bone(n,p,par)
 m=0 if style!='spectral' else 1;p=2 if style=='royal' else (1 if style=='spectral' else 13);t=3 if style=='royal' else 8;soul=6;bone=4;cloth=5;acc=9 if style=='corrupted' else 10 if style=='spectral' else 14 if style=='royal' else 8
 # Asymmetric ceremonial robe, layered with stitched hide and corrosion plates.
 g.cube('robe',[-7,4,-3],[14,22,7],cloth);g.cube('robe',[-9,10,-4],[18,5,2],p);g.cube('robe',[-8,5,-5],[16,2,1.3],t);g.cube('robe',[-5,7,4],[10,14,1],m);g.rod('robe',(-7,17,-4),(0,5,-5),1.0,.7,acc);g.rod('robe',(7,17,-4),(4,3,-5),1,.7,bone)
 g.cube('torso',[-5,25,-4],[10,11,7],m);g.cube('torso',[-6,28,-6],[12,5,3],p);g.cube('torso',[-2.5,28,-7.8],[5,5,1.4],soul);g.cube('torso',[-1.5,26,-8.4],[3,1,1],bone)
 g.cube('hood',[-5,36,-4],[10,10,7],cloth);g.cube('hood',[-4.2,41,-5],[8.4,4,4],m);g.rod('hood',(-4.5,43,-2),(-7,49,0),1.1,1.0,acc);g.rod('hood',(4.5,43,-2),(7,49,0),1.1,1.0,acc);g.cube('mask',[-3.8,35,-8],[7.6,5,3],p);g.cube('mask',[-3,36,-9.5],[6,2,1],t);g.cube('mask',[-2.8,35,-10],[1.1,1,1],soul);g.cube('mask',[1.7,35,-10],[1.1,1,1],soul);g.cube('mask',[-4.4,33,-9],[1.4,3,1.2],m);g.cube('mask',[3,33,-9],[1.4,3,1.2],m);g.rod('mask',(-3,34,-10),(3,34,-10),.45,.45,bone)
 # Long plague-beak and breathing grille.
 g.cube('beak',[-1.8,33,-15],[3.6,2,7],bone,[8,0,0],[0,34,-9]);g.cube('beak',[-1.35,32.5,-20],[2.7,1.5,7],bone,[13,0,0],[0,33,-17]);g.cube('beak',[-1,31.8,-25],[2,1,3],m);g.cube('beak',[-2,32,-15],[4,1,6],m);g.rod('beak',(-2,34,-12),(-2,33,-16),.55,.55,acc);g.rod('beak',(2,34,-12),(2,33,-16),.55,.55,acc);g.rod('beak',(-1.2,33,-20),(-1.2,32,-24),.4,.4,t);g.rod('beak',(1.2,33,-20),(1.2,32,-24),.4,.4,t)
 # Lopsided mantle and dangling iconography.
 g.cube('mantle_l',[-11,28,-1],[6,8,7],p,[0,0,-16],[-8,32,0]);g.cube('mantle_l',[-12,22,2],[7,10,5],cloth,[0,0,-9],[-8,29,2]);g.rod('mantle_l',(-9,31,-3),(-14,38,-2),1,1,bone)
 g.cube('mantle_r',[5,29,-2],[7,7,6],m,[0,0,14],[8,32,0]);g.cube('mantle_r',[7,22,2],[6,11,4],p,[0,0,7],[9,28,2]);g.rod('mantle_r',(8,32,-3),(13,38,-2),1,1,acc)
 g.cube('left_arm',[-10,24,-2],[4,9,5],p,[0,0,-20],[-8,28,0]);g.cube('right_arm',[6,24,-3],[4,9,5],m,[0,0,15],[8,28,0])
 # Staff is a plague standard, not a copy of the arcanist's crystal rod.
 g.rod('plague_staff',(8,3,-3),(8,39,-3),1.1,1.1,m);g.cube('plague_staff',[5.5,37,-5.8],[5,4,5],t);g.cube('plague_staff',[6.6,38,-7],[2.8,2,2],soul);g.rod('plague_staff',(5,39,-3),(3,45,-2),1,1,bone);g.rod('plague_staff',(11,39,-3),(14,45,-2),1,1,bone);g.cube('plague_staff',[7,27,-5],[2,7,2],acc)
 # Censer suspended on an animated chain, plus clapper bells to signal the plague pulse.
 g.rod('censer_chain',(-8,26,0),(-11,15,0),.45,.45,t);g.cube('censer',[-14,10,-3],[6,6,6],m);g.cube('censer',[-13,11,-4],[4,4,1],soul);g.cube('censer',[ -13,9,-4],[4,1,1],t);g.cube('censer',[-12,13,-4],[2,1,1],acc)
 for name,x in (('bell_l',-7),('bell_r',7)):
  g.rod(name,(x,34,1),(x,29,2),.8,.8,t);g.cube(name,[x-1.6,26,0],[3.2,4,3],t);g.cube(name,[x-.65,25,-.4],[1.3,2,2],soul)
 g.cube('satchel',[-8,15,3],[5,7,3],m);g.cube('satchel',[-8,18,2],[5,2,1],t)
 g.rod('halo',(-7,45,1),(-5,51,1),.8,.8,t);g.rod('halo',(-5,51,1),(5,51,1),.8,.8,t);g.rod('halo',(5,51,1),(7,45,1),.8,.8,t);g.cube('halo',[-1.6,48,0],[3.2,3,1],soul)
 for s in (-1,1):g.rod('cloud',(s*3,29,4),(s*9,23,6),1,.9,acc);g.rod('cloud',(s*9,23,6),(s*11,30,6),.8,.8,6)
 if style=='spectral':
  for s in (-1,1):g.rod('cloud',(s*5,33,4),(s*14,40,6),1.4,.9,10);g.rod('censer',(s*11,12,0),(s*17,6,2),.9,.8,6)
 if style=='royal':
  g.rod('halo',(-5,50,1),(0,58,1),1.1,1,14);g.rod('halo',(0,58,1),(5,50,1),1.1,1,14);g.cube('torso',[-6,25,-7],[12,2,1.5],14)
 if style=='corrupted':
  g.rod('beak',(0,34,-13),(1,28,-21),1.8,1.3,9);g.rod('censer',(-13,12,0),(-18,7,3),1.4,1.2,9);g.cube('robe',[4,4,0],[5,15,6],12,[0,0,12],[5,12,3])
 if stage in ('ascendant','exalted','champion','legendary'):
  g.cube('satchel',[-10,18,2],[7,7,4],acc);g.rod('hood',(-4,42,-1),(-9,49,1),1.1,1.0,bone);g.rod('hood',(4,42,-1),(9,49,1),1.1,1.0,bone)
 if stage in ('exalted','legendary'):
  g.rod('halo',(-9,47,1),(0,60,1),1,.9,acc);g.rod('halo',(0,60,1),(9,47,1),1,.9,acc);g.cube('cloud',[-3,29,5],[6,5,2],soul)
 return g.result(style,stage,6.0,4.5)

def design_archlich(style,stage,ident):
 g=Geo(ident);g.bone('root',(0,0,0),None)
 for n,p,par in [('float_core',(0,28,0),'root'),('robes',(0,23,1),'float_core'),('torso',(0,31,-1),'float_core'),('hood',(0,43,-1),'torso'),('crown',(0,49,-1),'hood'),('collar',(0,35,-2),'torso'),('mantle_l',(-9,34,1),'torso'),('mantle_r',(9,34,1),'torso'),('upper_arm_l',(-8,34,0),'torso'),('upper_arm_r',(8,34,0),'torso'),('lower_arm_l',(-6,27,2),'torso'),('lower_arm_r',(6,27,2),'torso'),('staff',(11,29,-4),'upper_arm_r'),('orb_l',(-14,38,1),'root'),('orb_r',(14,38,1),'root'),('orb_top',(0,57,1),'root'),('halo',(0,53,4),'root'),('cape_l',(-8,17,4),'robes'),('cape_r',(8,17,4),'robes'),('sash',(0,23,-4),'robes')]:g.bone(n,p,par)
 m=0 if style!='spectral' else 1;p=2 if style=='royal' else (1 if style=='spectral' else 13);t=3 if style=='royal' else 8;soul=6;bone=4;cloth=5;acc=9 if style=='corrupted' else 10 if style=='spectral' else 14 if style=='royal' else 8
 # A floating monarch torso, not a humanoid wearing a hat: separated lower robes, four articulated arms and orbiting regalia.
 g.cube('float_core',[-4,26,-4],[8,9,7],m);g.cube('float_core',[-2,29,-6],[4,4,2],soul);g.cube('robes',[-9,10,-3],[18,18,8],cloth);g.cube('robes',[-11,14,-4],[22,5,2],p);g.cube('robes',[-8,8,-5],[16,3,2],t);g.cube('robes',[-3.5,11,-6],[7,9,1],m);g.cube('robes',[-12,5,1],[7,16,1],cloth,[0,0,-9],[-8,12,1]);g.cube('robes',[5,5,1],[7,16,1],cloth,[0,0,9],[8,12,1])
 for s in (-1,1):
  g.cube('robes',[s*4-1.5,1,0],[3,12,6],cloth,[0,0,s*9],[s*5,10,2]);g.rod('robes',(s*5,10,-3),(s*8,2,-4),1,.8,acc)
 g.cube('torso',[-5,30,-4],[10,12,7],m);g.cube('torso',[-6,34,-6],[12,5,3],p);g.cube('torso',[-2.5,33,-7.8],[5,5,1.4],soul);g.cube('torso',[-2,39,-3],[4,2,5],t);g.rod('torso',(-4,31,-7),(4,31,-7),.85,.85,bone);g.rod('torso',(-4.4,34,-7),(4.4,34,-7),.85,.85,bone);g.rod('torso',(-3.6,37,-7),(3.6,37,-7),.75,.75,bone)
 g.cube('hood',[-5,41,-4],[10,9,7],cloth);g.cube('hood',[-4,45,-6],[8,4,3],m);g.cube('hood',[-2.6,43,-7.5],[5.2,2,1],bone);g.cube('hood',[-1.7,44,-8],[1.2,1,1],soul);g.cube('hood',[.5,44,-8],[1.2,1,1],soul)
 # Three-pronged crown rises beyond the hood silhouette.
 g.cube('crown',[-5.5,48,-4],[11,2,7],t);g.rod('crown',(-5,49,-3),(-8,57,-3),1.3,1.2,acc);g.rod('crown',(-2,49,-3),(-3,60,-3),1.1,1.1,bone);g.rod('crown',(2,49,-3),(3,60,-3),1.1,1.1,bone);g.rod('crown',(5,49,-3),(8,57,-3),1.3,1.2,acc);g.cube('crown',[-1.7,55,-4],[3.4,3,2],soul)
 g.cube('collar',[-9,34,-3],[18,4,7],t);g.rod('collar',(-8,36,-5),(0,41,-6),1.1,1,bone);g.rod('collar',(8,36,-5),(0,41,-6),1.1,1,bone)
 g.cube('mantle_l',[-14,32,-1],[7,7,8],p,[0,0,-13],[-10,36,1]);g.cube('mantle_r',[7,32,-1],[7,7,8],p,[0,0,13],[10,36,1]);g.rod('mantle_l',(-12,37,0),(-18,42,1),1.5,1.3,acc);g.rod('mantle_r',(12,37,0),(18,42,1),1.5,1.3,acc);g.rod('mantle_l',(-14,34,2),(-23,39,4),1.2,1.0,bone);g.rod('mantle_l',(-23,39,4),(-25,33,5),.9,.9,acc);g.rod('mantle_r',(14,34,2),(23,39,4),1.2,1.0,bone);g.rod('mantle_r',(23,39,4),(25,33,5),.9,.9,acc)
 # Four arms: upper pair holds an authority staff; lower pair conducts orbiting sigils.
 g.cube('upper_arm_l',[-14,31,-1],[7,5,5],m,[0,0,-12],[-10,34,0]);g.cube('upper_arm_r',[7,31,-1],[7,5,5],m,[0,0,12],[10,34,0]);g.cube('lower_arm_l',[-15,25,1],[7,4,5],p,[0,0,-8],[-11,27,2]);g.cube('lower_arm_r',[8,25,1],[7,4,5],p,[0,0,8],[11,27,2]);g.rod('upper_arm_l',(-14,33,-1),(-18,33,-2),.8,.8,bone);g.rod('upper_arm_r',(14,33,-1),(18,33,-2),.8,.8,bone);g.rod('lower_arm_l',(-14,26,1),(-19,24,2),.8,.8,bone);g.rod('lower_arm_r',(14,26,1),(19,24,2),.8,.8,bone);g.rod('upper_arm_l',(-18,33,-2),(-21,30,-3),.65,.65,bone);g.rod('upper_arm_l',(-18,33,-2),(-22,35,-3),.65,.65,bone);g.rod('upper_arm_r',(18,33,-2),(21,30,-3),.65,.65,bone);g.rod('upper_arm_r',(18,33,-2),(22,35,-3),.65,.65,bone);g.rod('lower_arm_l',(-19,24,2),(-23,21,3),.65,.65,acc);g.rod('lower_arm_l',(-19,24,2),(-23,26,3),.65,.65,bone);g.rod('lower_arm_r',(19,24,2),(23,21,3),.65,.65,acc);g.rod('lower_arm_r',(19,24,2),(23,26,3),.65,.65,bone)
 g.rod('staff',(11,4,-4),(11,45,-4),1.3,1.3,m);g.cube('staff',[8,41,-7],[6,6,6],t);g.cube('staff',[9.5,43,-8.5],[3,3,3],soul);g.rod('staff',(10,44,-4),(6,51,-4),1,1,acc);g.rod('staff',(12,44,-4),(16,51,-4),1,1,acc)
 g.rod('halo',(-13,53,4),(-10,62,4),.9,.9,t);g.rod('halo',(-10,62,4),(0,66,4),.9,.9,t);g.rod('halo',(0,66,4),(10,62,4),.9,.9,t);g.rod('halo',(10,62,4),(13,53,4),.9,.9,t);g.rod('halo',(-13,53,4),(0,48,4),.8,.8,t);g.rod('halo',(0,48,4),(13,53,4),.8,.8,t);g.cube('halo',[-2.5,59,2],[5,5,2],soul)
 for n,x,y in [('orb_l',-15,39),('orb_r',15,39),('orb_top',0,63)]:g.cube(n,[x-2,y-2,-1],[4,4,3],soul);g.cube(n,[x-1,y-1,-2],[2,2,1],bone)
 g.cube('cape_l',[-12,9,4],[6,15,1],cloth,[0,0,-13],[-9,17,4]);g.cube('cape_r',[6,9,4],[6,15,1],cloth,[0,0,13],[9,17,4]);g.cube('cape_l',[-15,5,3],[4,13,.8],p,[0,0,-18],[-12,13,4]);g.cube('cape_r',[11,5,3],[4,13,.8],p,[0,0,18],[14,13,4]);g.rod('cape_l',(-10,15,5),(-17,5,7),.9,.8,acc);g.rod('cape_r',(10,15,5),(17,5,7),.9,.8,acc)
 g.cube('sash',[-2,20,-6],[4,10,1],t,[0,0,-7],[0,25,-5]);g.cube('sash',[-1.4,21,-7],[2.8,3,1],soul)
 if style=='spectral':
  for s in (-1,1):g.rod('mantle_l' if s<0 else 'mantle_r',(s*11,36,2),(s*19,47,4),1.2,1,10);g.rod('halo',(s*9,59,4),(s*15,52,4),.8,.8,6)
 if style=='royal':
  g.rod('crown',(-7,51,-3),(-12,62,-2),1.2,1.2,14);g.rod('crown',(7,51,-3),(12,62,-2),1.2,1.2,14);g.cube('collar',[-10,34,-4],[20,2,8],14)
 if style=='corrupted':
  g.rod('crown',(-4,52,-3),(-10,60,-3),1.3,1.1,9);g.rod('crown',(4,52,-3),(9,57,-3),1.7,1.1,9);g.cube('float_core',[2,28,-5],[3,8,2],12,[0,0,16],[3,32,-4])
 if stage in ('ascendant','exalted','champion','legendary'):
  for s in (-1,1):g.rod('lower_arm_l' if s<0 else 'lower_arm_r',(s*8,28,2),(s*14,35,3),.8,.8,acc)
 if stage in ('exalted','legendary'):
  g.rod('halo',(-14,54,4),(0,68,4),1,.9,acc);g.rod('halo',(0,68,4),(14,54,4),1,.9,acc);g.cube('orb_top',[-3,63,-1],[6,6,3],soul)
 return g.result(style,stage,7.0,5.5)

BUILDERS={'soul_reaver':design_soul_reaver,'crypt_chariot':design_crypt_chariot,'plague_hierophant':design_plague_hierophant,'archlich':design_archlich}
for sp,builder in BUILDERS.items():
 for style in STYLES:atlas(sp,style,TEX/f'{sp}_forms'/f'{style}.png')
 base=[]
 for stage in ('standard','elite','champion','legendary'):
  base.append(builder('standard',stage,f'geometry.gravebound.{sp}' if stage=='standard' else f'geometry.gravebound.{sp}_{stage}'))
 (GEO/f'{sp}.geo.json').write_text(json.dumps({'format_version':'1.12.0','minecraft:geometry':base},indent=2)+'\n')
 evo=[]
 for style,stage in EVOS:
  evo.append(builder(style,stage,f'geometry.gravebound.{sp}_evolution_{stage if stage=='standard' else style+'_'+stage}'))
 (GEO/f'{sp}_evolution.geo.json').write_text(json.dumps({'format_version':'1.12.0','minecraft:geometry':evo},indent=2)+'\n')

# Species-specific animation sets. Bone names exist across all geometry variants of each line.
anim_path=RP/'animations/gravebound.animation.json'; ad=json.loads(anim_path.read_text()); A=ad['animations']
def keys(ts,vs):return {str(t):v for t,v in zip(ts,vs)}
for sp in BUILDERS:
 if sp in ('soul_reaver','crypt_chariot'):
  if sp=='soul_reaver':
   idle={'steed_body':{'position':keys([0,1,2],[[0,0,0],[0,.18,0],[0,0,0]])},'steed_head':{'rotation':keys([0,1,2],[[0,0,0],[2,0,0],[0,0,0]])},'mantle':{'rotation':keys([0,1,2],[[0,0,0],[0,0,2],[0,0,0]])}}
   move={'steed_body':{'position':keys([0,.2,.4,.6,.8],[[0,0,0],[0,.9,0],[0,0,0],[0,.9,0],[0,0,0]])},'fore_l':{'rotation':keys([0,.2,.4,.6,.8],[[24,0,0],[-18,0,0],[-24,0,0],[18,0,0],[24,0,0]])},'fore_r':{'rotation':keys([0,.2,.4,.6,.8],[[-18,0,0],[24,0,0],[18,0,0],[-24,0,0],[-18,0,0]])},'hind_l':{'rotation':keys([0,.2,.4,.6,.8],[[-22,0,0],[16,0,0],[22,0,0],[-16,0,0],[-22,0,0]])},'hind_r':{'rotation':keys([0,.2,.4,.6,.8],[[16,0,0],[-22,0,0],[-16,0,0],[22,0,0],[16,0,0]])},'mantle':{'rotation':keys([0,.4,.8],[[0,0,0],[0,0,10],[0,0,0]])}}
   attack={'scythe':{'rotation':keys([0,.18,.38,.7],[[0,0,0],[-20,0,0],[28,0,0],[0,0,0]])},'rider_torso':{'rotation':keys([0,.18,.38,.7],[[0,0,0],[10,0,0],[-8,0,0],[0,0,0]])}}
   hurt={'steed_body':{'rotation':keys([0,.12,.28,.5],[[0,0,0],[0,0,5],[0,0,-3],[0,0,0]])},'rider_torso':{'rotation':keys([0,.12,.28,.5],[[0,0,0],[-8,0,0],[5,0,0],[0,0,0]])}}
  else:
   idle={'steed_l_body':{'position':keys([0,1,2],[[0,0,0],[0,.15,0],[0,0,0]])},'steed_r_body':{'position':keys([0,1,2],[[0,0,0],[0,.15,0],[0,0,0]])},'banner':{'rotation':keys([0,1,2],[[0,0,0],[0,0,2],[0,0,0]])}}
   gait=keys([0,.2,.4,.6,.8],[[25,0,0],[-18,0,0],[-25,0,0],[18,0,0],[25,0,0]])
   gait_alt=keys([0,.2,.4,.6,.8],[[-18,0,0],[25,0,0],[18,0,0],[-25,0,0],[-18,0,0]])
   gait_rear=keys([0,.2,.4,.6,.8],[[-20,0,0],[15,0,0],[20,0,0],[-15,0,0],[-20,0,0]])
   gait_rear_alt=keys([0,.2,.4,.6,.8],[[15,0,0],[-20,0,0],[-15,0,0],[20,0,0],[15,0,0]])
   move={'steed_l_body':{'position':keys([0,.2,.4,.6,.8],[[0,0,0],[0,.7,0],[0,0,0],[0,.7,0],[0,0,0]])},'steed_r_body':{'position':keys([0,.2,.4,.6,.8],[[0,0,0],[0,.7,0],[0,0,0],[0,.7,0],[0,0,0]])},'steed_l_front_near':{'rotation':gait},'steed_l_front_far':{'rotation':gait_alt},'steed_l_rear_near':{'rotation':gait_rear},'steed_l_rear_far':{'rotation':gait_rear_alt},'steed_r_front_near':{'rotation':gait_alt},'steed_r_front_far':{'rotation':gait},'steed_r_rear_near':{'rotation':gait_rear_alt},'steed_r_rear_far':{'rotation':gait_rear},'banner':{'rotation':keys([0,.4,.8],[[0,0,0],[0,0,9],[0,0,0]])},'wheel_l':{'rotation':keys([0,.4,.8],[[0,0,0],[28,0,0],[56,0,0]])},'wheel_r':{'rotation':keys([0,.4,.8],[[0,0,0],[28,0,0],[56,0,0]])}}
   attack={'launcher_arm':{'rotation':keys([0,.2,.4,.75],[[0,0,0],[-8,0,0],[15,0,0],[0,0,0]])},'launcher':{'position':keys([0,.2,.4,.75],[[0,0,0],[0,-.6,0],[0,0,0],[0,0,0]])}}
   hurt={'chariot_coffin':{'rotation':keys([0,.1,.25,.5],[[0,0,0],[0,0,4],[0,0,-2],[0,0,0]])},'banner':{'rotation':keys([0,.1,.25,.5],[[0,0,0],[7,0,0],[-3,0,0],[0,0,0]])}}
  A[f'animation.gravebound.{sp}.idle']={'loop':True,'animation_length':2,'bones':idle}
  A[f'animation.gravebound.{sp}.move']={'loop':True,'animation_length':.8,'bones':move}
  A[f'animation.gravebound.{sp}.attack']={'loop':False,'animation_length':.8,'bones':attack}
  A[f'animation.gravebound.{sp}.hurt']={'loop':False,'animation_length':.5,'bones':hurt}
 elif sp=='plague_hierophant':
  A[f'animation.gravebound.{sp}.idle']={'loop':True,'animation_length':3,'bones':{'robe':{'position':keys([0,1.5,3],[[0,0,0],[0,.25,0],[0,0,0]])},'hood':{'rotation':keys([0,1.5,3],[[0,0,0],[0,2,0],[0,0,0]])},'censer':{'rotation':keys([0,1.5,3],[[0,0,0],[0,0,10],[0,0,0]])}}}
  A[f'animation.gravebound.{sp}.move']={'loop':True,'animation_length':1.2,'bones':{'robe':{'position':keys([0,.6,1.2],[[0,0,0],[0,.5,0],[0,0,0]])},'cloud':{'rotation':keys([0,.6,1.2],[[0,0,0],[0,10,0],[0,0,0]])}}}
  A[f'animation.gravebound.{sp}.attack']={'loop':False,'animation_length':.9,'bones':{'plague_staff':{'rotation':keys([0,.2,.45,.9],[[0,0,0],[-12,0,0],[16,0,0],[0,0,0]])},'censer_chain':{'rotation':keys([0,.2,.45,.9],[[0,0,0],[0,0,-14],[0,0,13],[0,0,0]])},'torso':{'rotation':keys([0,.2,.45,.9],[[0,0,0],[0,-4,0],[0,5,0],[0,0,0]])}}}
  A[f'animation.gravebound.{sp}.hurt']={'loop':False,'animation_length':.5,'bones':{'torso':{'rotation':keys([0,.1,.25,.5],[[0,0,0],[8,0,0],[-3,0,0],[0,0,0]])},'hood':{'rotation':keys([0,.1,.25,.5],[[0,0,0],[7,0,0],[-3,0,0],[0,0,0]])}}}
 else:
  A[f'animation.gravebound.{sp}.idle']={'loop':True,'animation_length':3,'bones':{'float_core':{'position':keys([0,1.5,3],[[0,0,0],[0,.55,0],[0,0,0]]),'rotation':keys([0,1.5,3],[[0,0,0],[0,1.5,0],[0,0,0]])},'halo':{'rotation':keys([0,1.5,3],[[0,0,0],[0,12,0],[0,0,0]])},'orb_l':{'position':keys([0,1.5,3],[[0,0,0],[-1,.5,0],[0,0,0]])},'orb_r':{'position':keys([0,1.5,3],[[0,0,0],[1,-.5,0],[0,0,0]])}}}
  A[f'animation.gravebound.{sp}.move']={'loop':True,'animation_length':1.2,'bones':{'float_core':{'position':keys([0,.6,1.2],[[0,0,0],[0,.8,0],[0,0,0]])},'cape_l':{'rotation':keys([0,.6,1.2],[[0,0,0],[0,0,-7],[0,0,0]])},'cape_r':{'rotation':keys([0,.6,1.2],[[0,0,0],[0,0,7],[0,0,0]])}}}
  A[f'animation.gravebound.{sp}.attack']={'loop':False,'animation_length':1.0,'bones':{'staff':{'rotation':keys([0,.2,.5,1],[[0,0,0],[-14,0,0],[20,0,0],[0,0,0]])},'upper_arm_l':{'rotation':keys([0,.2,.5,1],[[0,0,0],[0,0,-12],[0,0,10],[0,0,0]])},'lower_arm_r':{'rotation':keys([0,.2,.5,1],[[0,0,0],[0,0,16],[0,0,-12],[0,0,0]])}}}
  A[f'animation.gravebound.{sp}.hurt']={'loop':False,'animation_length':.5,'bones':{'float_core':{'rotation':keys([0,.1,.25,.5],[[0,0,0],[8,0,0],[-3,0,0],[0,0,0]])},'hood':{'rotation':keys([0,.1,.25,.5],[[0,0,0],[7,0,0],[-3,0,0],[0,0,0]])}}}
anim_path.write_text(json.dumps(ad,indent=2)+'\n')

# Client entities preserve the same rank/doctrine/evolution rendering contract as existing species.
for sp,builder in BUILDERS.items():
 d=json.loads((CLIENT/'death_knight.entity.json').read_text());desc=d['minecraft:client_entity']['description'];desc['identifier']=f'gravebound:{sp}'
 desc['textures']={'default':f'textures/entity/{sp}_forms/standard','elite':f'textures/entity/{sp}_forms/standard','champion':f'textures/entity/{sp}_forms/royal','legendary':f'textures/entity/{sp}_forms/royal','evolution_standard':f'textures/entity/evolution/standard_armour','evolution_spectral':f'textures/entity/evolution/spectral_armour','evolution_royal':f'textures/entity/evolution/royal_armour','evolution_corrupted':f'textures/entity/evolution/corrupted_armour'}
 geo={'default':f'geometry.gravebound.{sp}','elite':f'geometry.gravebound.{sp}_elite','champion':f'geometry.gravebound.{sp}_champion','legendary':f'geometry.gravebound.{sp}_legendary'}
 for key in ['champion_ravager','champion_oathbreaker','champion_bastion','champion_grave_sentinel','champion_veil_stalker','champion_riftblade','champion_soul_sniper','champion_bone_ballista','champion_grave_cantor','champion_soul_shepherd','champion_harbinger','champion_plague_oracle']:geo[key]=geo['champion']
 for key in ['legendary_ravager','legendary_oathbreaker','legendary_bastion','legendary_grave_sentinel','legendary_veil_stalker','legendary_riftblade','legendary_soul_sniper','legendary_bone_ballista','legendary_grave_cantor','legendary_soul_shepherd','legendary_harbinger','legendary_plague_oracle']:geo[key]=geo['legendary']
 for key,tail in [('evolution_standard','standard'),('evolution_spectral_ascendant','spectral_ascendant'),('evolution_royal_ascendant','royal_ascendant'),('evolution_corrupted_ascendant','corrupted_ascendant'),('evolution_spectral_exalted','spectral_exalted'),('evolution_royal_exalted','royal_exalted'),('evolution_corrupted_exalted','corrupted_exalted')]:geo[key]=f'geometry.gravebound.{sp}_evolution_{tail}'
 desc['geometry']=geo;desc['animations']={a:f'animation.gravebound.{sp}.{a}' for a in ('idle','move','attack','hurt')};desc['scripts']={'animate':[{'idle':'query.modified_move_speed <= 0.02 && variable.attack_time <= 0.0'},{'move':'query.modified_move_speed > 0.02 && variable.attack_time <= 0.0'},{'attack':'variable.attack_time > 0.0'},{'hurt':'query.hurt_time > 0.0'}]}
 (CLIENT/f'{sp}.entity.json').write_text(json.dumps(d,indent=2)+'\n')

# Behavior entities inherit proven ownership, follow, rank and evolution events, then receive species-specific combat systems.
BASE_STATS={
 'soul_reaver':(178,24,.335,2.1,3.15),
 'crypt_chariot':(285,18,.205,3.4,3.2),
 'plague_hierophant':(112,5,.23,1.25,2.95),
 'archlich':(238,11,.265,1.45,3.25),
}
for sp,(hp,atk,mov,wid,hei) in BASE_STATS.items():
 template='grave_arcanist' if sp in ('plague_hierophant','archlich') else 'death_knight'
 d=json.loads((BP/'entities'/f'{template}.json').read_text());e=d['minecraft:entity'];e['description']['identifier']=f'gravebound:{sp}';c=e['components'];groups=e['component_groups']
 c['minecraft:health']={'value':hp,'max':hp};c['minecraft:attack']={'damage':atk};c['minecraft:movement']={'value':mov};c['minecraft:collision_box']={'width':wid,'height':hei};c['minecraft:follow_range']={'value':48 if sp=='archlich' else 42}
 if sp in ('plague_hierophant','archlich','crypt_chariot'):
  c['minecraft:shooter']={'def':'minecraft:shulker_bullet','sound':'shoot'}
  c['minecraft:behavior.ranged_attack']={'priority':3,'attack_interval_min':2.0 if sp=='archlich' else 2.7 if sp=='crypt_chariot' else 2.5,'attack_interval_max':2.8 if sp=='archlich' else 3.5 if sp=='crypt_chariot' else 3.2,'attack_radius':30 if sp=='archlich' else 25 if sp=='crypt_chariot' else 22,'swing':True}
  if sp in ('plague_hierophant','archlich'):
   c.pop('minecraft:behavior.melee_attack',None)
   c.pop('minecraft:navigation.walk',None)
  if sp=='archlich':
   c['minecraft:can_fly']={};c['minecraft:movement.fly']={};c['minecraft:navigation.fly']={'can_path_from_air':True}
   c['minecraft:behavior.random_fly']={'priority':6,'xz_dist':7,'y_dist':4,'y_offset':1,'avoid_damage_blocks':True}
 elif sp=='soul_reaver':
  c['minecraft:behavior.melee_attack']={'priority':3,'speed_multiplier':1.5,'track_target':True};c['minecraft:navigation.walk']={'can_path_over_water':True,'avoid_water':False,'can_pass_doors':False,'can_open_doors':False}
 # Scale rank groups consistently while retaining the common evolution and doctrine selectors.
 for key,mult,amult,vmult,var in [('gravebound:elite',1.3,1.15,1.04,1),('gravebound:champion',1.7,1.35,1.08,2),('gravebound:legendary',2.2,1.65,1.12,3)]:
  if key in groups:
   h=round(hp*mult);a=round(atk*amult);groups[key]['minecraft:health']={'value':h,'max':h};groups[key]['minecraft:attack']={'damage':max(2,a)};groups[key]['minecraft:movement']={'value':mov*vmult};groups[key]['minecraft:variant']={'value':var}
 if sp=='crypt_chariot':
  for k in ('gravebound:elite','gravebound:champion','gravebound:legendary'):
   if k in groups:groups[k]['minecraft:attack']={'damage':max(12,groups[k]['minecraft:attack']['damage'])}
 (BP/'entities'/f'{sp}.json').write_text(json.dumps(d,indent=2)+'\n')

# Summon, ownership, targeting, spatial separation, roles and soul classification.
p=BP/'scripts/main.js';s=p.read_text()
anchor=' {id:"soulweaver",name:"Soulweaver",mana:136,rank:3,ritual:3,souls:{arcane:7,ancient:3,refined:1},desc:"Legion support mystic. Weaves regeneration and protective wards through nearby allied undead."}\n];'
addition=''' {id:"soulweaver",name:"Soulweaver",mana:136,rank:3,ritual:3,souls:{arcane:7,ancient:3,refined:1},desc:"Legion support mystic. Weaves regeneration and protective wards through nearby allied undead."},
 {id:"soul_reaver",name:"Soul Reaver",mana:165,rank:3,ritual:3,souls:{warrior:8,beast:6,ancient:4,void:2},desc:"Mounted executioner with a hooked soul-scythe. Hunts wounded enemies and returns stolen vitality to itself."},
 {id:"crypt_chariot",name:"Crypt Chariot",mana:210,rank:4,ritual:4,souls:{warrior:9,ancient:8,beast:7,refined:2},desc:"A coffin-armoured mobile siege platform pulled by two spectral steeds. Its necrotic ballista disrupts clustered enemies."},
 {id:"plague_hierophant",name:"Plague Hierophant",mana:175,rank:3,ritual:3,souls:{arcane:10,void:4,ancient:3},desc:"Masked plague priest whose censer and contagion rites weaken enemy formations from range."},
 {id:"archlich",name:"Archlich",mana:290,rank:5,ritual:4,souls:{arcane:15,sovereign:5,void:8,ancient:7},desc:"A floating sovereign archmage with four arms and a crown of orbiting soul-crystals. Commands devastating void rites."}
];'''
if addition.splitlines()[0].strip() not in s:
 if anchor not in s: raise RuntimeError('SUMMONS insertion anchor missing')
 s=s.replace(anchor,addition)
# Extend ownable type registry.
s=s.replace('"gravebound:dread_cavalier","gravebound:grave_lancer","gravebound:grave_arcanist","gravebound:soulweaver"\n]);','"gravebound:dread_cavalier","gravebound:grave_lancer","gravebound:grave_arcanist","gravebound:soulweaver",\n  "gravebound:soul_reaver","gravebound:crypt_chariot","gravebound:plague_hierophant","gravebound:archlich"\n]);')
# Soul classification before generic categories.
s=s.replace('if(id.includes("witch")||id.includes("evoker")||id.includes("blaze")||id.includes("ghast")||id.includes("soul_devourer")||id.includes("grave_arcanist")||id.includes("soulweaver"))return "arcane";','if(id.includes("archlich")||id.includes("plague_hierophant")||id.includes("witch")||id.includes("evoker")||id.includes("blaze")||id.includes("ghast")||id.includes("soul_devourer")||id.includes("grave_arcanist")||id.includes("soulweaver"))return "arcane";')
s=s.replace('if(id.includes("skeleton")||id.includes("zombie")||id.includes("pillager")||id.includes("vindicator")||id.includes("crypt_king")||id.includes("grave_knight")||id.includes("death_knight")||id.includes("bone_archer")||id.includes("skeletal_thrall"))return "warrior";','if(id.includes("skeleton")||id.includes("zombie")||id.includes("pillager")||id.includes("vindicator")||id.includes("crypt_king")||id.includes("grave_knight")||id.includes("death_knight")||id.includes("bone_archer")||id.includes("skeletal_thrall")||id.includes("soul_reaver")||id.includes("crypt_chariot"))return "warrior";')
# combat roles
s=s.replace('if(id==="grave_lancer")return "skirmisher";','if(id==="grave_lancer"||id==="soul_reaver")return "skirmisher";\n  if(id==="crypt_chariot")return "artillery";\n  if(id==="plague_hierophant"||id==="archlich")return "hexer";')
# formation spacing
s=s.replace('"gravebound:dread_cavalier":3.05,"gravebound:grave_lancer":3.0,"gravebound:grave_arcanist":2.8,"gravebound:soulweaver":2.9','"gravebound:dread_cavalier":3.05,"gravebound:grave_lancer":3.0,"gravebound:grave_arcanist":2.8,"gravebound:soulweaver":2.9,\n  "gravebound:soul_reaver":3.1,"gravebound:crypt_chariot":3.2,"gravebound:plague_hierophant":2.95,"gravebound:archlich":3.25')
s=s.replace('"gravebound:dread_cavalier":2.0,"gravebound:grave_lancer":1.8,"gravebound:grave_arcanist":1.15,"gravebound:soulweaver":1.25','"gravebound:dread_cavalier":2.0,"gravebound:grave_lancer":1.8,"gravebound:grave_arcanist":1.15,"gravebound:soulweaver":1.25,\n  "gravebound:soul_reaver":2.1,"gravebound:crypt_chariot":3.4,"gravebound:plague_hierophant":1.25,"gravebound:archlich":1.45')
s=s.replace('const LEGION_FLYERS=new Set(["gravebound:wraith","gravebound:grave_seraph","gravebound:soulweaver"]);','const LEGION_FLYERS=new Set(["gravebound:wraith","gravebound:grave_seraph","gravebound:soulweaver","gravebound:archlich"]);')
# Basic and ascended pulse branches are deliberately separate so the advanced pulse does not stack with base effects.
needle='  }else if(id==="soulweaver"){\n    for(const a of alliesNear(entity,10)){a.addEffect("regeneration",85,{amplifier:0,showParticles:false});a.addEffect("resistance",55,{amplifier:0,showParticles:false});}particle(dim,"soul_mote",{x:pos.x,y:pos.y+2,z:pos.z});ringFX(dim,pos,3.4,14);\n  }\n}'
insert='''  }else if(id==="soulweaver"){
    for(const a of alliesNear(entity,10)){a.addEffect("regeneration",85,{amplifier:0,showParticles:false});a.addEffect("resistance",55,{amplifier:0,showParticles:false});}particle(dim,"soul_mote",{x:pos.x,y:pos.y+2,z:pos.z});ringFX(dim,pos,3.4,14);
  }else if(id==="soul_reaver"){
    const prey=hostileNear(entity,12).sort((a,b)=>legionHealthRatio(a)-legionHealthRatio(b))[0];if(prey){entity.addEffect("speed",70,{amplifier:1,showParticles:false});prey.applyDamage(Math.round(11*scale),{cause:"entityAttack",damagingEntity:entity});prey.addEffect("weakness",70,{amplifier:0,showParticles:false});entity.addEffect("regeneration",60,{amplifier:0,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+1.8,z:pos.z},{x:prey.location.x,y:prey.location.y+0.8,z:prey.location.z},11);particle(dim,"void_rift",{x:prey.location.x,y:prey.location.y+0.8,z:prey.location.z});}
  }else if(id==="crypt_chariot"){
    const foes=hostileNear(entity,22).slice(0,6);if(foes.length){ringFX(dim,pos,4.5,18);for(const t of foes){t.applyDamage(Math.round(10*scale),{cause:"magic",damagingEntity:entity});t.addEffect("slowness",90,{amplifier:0,showParticles:false});particle(dim,"bone_shard",{x:t.location.x,y:t.location.y+0.8,z:t.location.z});}particle(dim,"soul_arc",{x:pos.x,y:pos.y+2.6,z:pos.z});}
  }else if(id==="plague_hierophant"){
    const foes=hostileNear(entity,13).slice(0,5);for(const t of foes){t.applyDamage(Math.round(4*scale),{cause:"magic",damagingEntity:entity});t.addEffect("poison",95,{amplifier:0,showParticles:false});t.addEffect("weakness",80,{amplifier:0,showParticles:false});t.addEffect("slowness",55,{amplifier:0,showParticles:false});particle(dim,"necrotic_ash",{x:t.location.x,y:t.location.y+0.8,z:t.location.z});}if(foes.length){ringFX(dim,pos,4.2,18);particle(dim,"grave_rune",{x:pos.x,y:pos.y+2,z:pos.z});}
  }else if(id==="archlich"){
    const foes=hostileNear(entity,25).slice(0,4);for(const t of foes){t.applyDamage(Math.round(13*scale),{cause:"magic",damagingEntity:entity});t.addEffect("weakness",100,{amplifier:0,showParticles:false});t.addEffect("slowness",75,{amplifier:0,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+2.7,z:pos.z},{x:t.location.x,y:t.location.y+0.9,z:t.location.z},14);particle(dim,"void_rift",{x:t.location.x,y:t.location.y+0.9,z:t.location.z});}entity.addEffect("resistance",70,{amplifier:0,showParticles:false});particle(dim,"lich_crown",{x:pos.x,y:pos.y+3,z:pos.z});
  }
}'''
if 'else if(id==="soul_reaver")' not in s[s.index('function missingSpeciesPulse'):s.index('function ascendedMissingSpeciesPulse')]:
 if needle not in s: raise RuntimeError('Basic pulse anchor missing')
 s=s.replace(needle,insert)
needle2='  else if(id==="grave_lancer"){entity.addEffect("speed",120,{amplifier:legendary?4:3,showParticles:false});for(const t of hostileNear(entity,legendary?24:20).slice(0,legendary?4:2)){t.applyDamage(Math.round((legendary?20:16)*scale),{cause:"entityAttack",damagingEntity:entity});t.addEffect("slowness",130,{amplifier:2,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+1.5,z:pos.z},{x:t.location.x,y:t.location.y+1,z:t.location.z},14);}}'
insert2=needle2+'''
  else if(id==="soul_reaver"){entity.addEffect("speed",120,{amplifier:legendary?3:2,showParticles:false});const prey=hostileNear(entity,legendary?18:14).sort((a,b)=>legionHealthRatio(a)-legionHealthRatio(b))[0];if(prey){prey.applyDamage(Math.round((legendary?22:17)*scale),{cause:"entityAttack",damagingEntity:entity});prey.addEffect("weakness",140,{amplifier:1,showParticles:false});entity.addEffect("regeneration",100,{amplifier:1,showParticles:false});particle(dim,"void_rift",{x:prey.location.x,y:prey.location.y+1,z:prey.location.z});}}
  else if(id==="crypt_chariot"){const foes=hostileNear(entity,legendary?28:23).slice(0,legendary?10:7);if(foes.length){ringFX(dim,pos,legendary?7:5.5,24);for(const t of foes){t.applyDamage(Math.round((legendary?18:14)*scale),{cause:"magic",damagingEntity:entity});t.addEffect("slowness",140,{amplifier:1,showParticles:false});t.addEffect("weakness",100,{amplifier:0,showParticles:false});particle(dim,"bone_shard",{x:t.location.x,y:t.location.y+1,z:t.location.z});}burstFX(dim,{x:pos.x,y:pos.y+1,z:pos.z},legendary?5:3.5);}}
  else if(id==="plague_hierophant"){const foes=hostileNear(entity,legendary?17:14).slice(0,legendary?8:6);for(const t of foes){t.applyDamage(Math.round((legendary?10:7)*scale),{cause:"magic",damagingEntity:entity});t.addEffect("poison",legendary?190:145,{amplifier:legendary?1:0,showParticles:false});t.addEffect("weakness",150,{amplifier:1,showParticles:false});t.addEffect("slowness",110,{amplifier:1,showParticles:false});particle(dim,"necrotic_ash",{x:t.location.x,y:t.location.y+1,z:t.location.z});}if(foes.length){ringFX(dim,pos,legendary?6.5:5,22);particle(dim,"grave_rune",{x:pos.x,y:pos.y+2.4,z:pos.z});}}
  else if(id==="archlich"){const foes=hostileNear(entity,legendary?32:27).slice(0,legendary?8:5);for(const t of foes){t.applyDamage(Math.round((legendary?23:17)*scale),{cause:"magic",damagingEntity:entity});t.addEffect("weakness",legendary?160:125,{amplifier:1,showParticles:false});t.addEffect("slowness",legendary?130:95,{amplifier:1,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+3,z:pos.z},{x:t.location.x,y:t.location.y+0.9,z:t.location.z},16);particle(dim,"void_rift",{x:t.location.x,y:t.location.y+1,z:t.location.z});}for(const a of alliesNear(entity,legendary?14:10))a.addEffect("resistance",legendary?130:90,{amplifier:0,showParticles:false});particle(dim,"lich_crown",{x:pos.x,y:pos.y+3.3,z:pos.z});ringFX(dim,pos,legendary?7:5.5,24);}'''
if 'else if(id==="soul_reaver")' not in s[s.index('function ascendedMissingSpeciesPulse'):s.index('function mutationPulse')]:
 if needle2 not in s: raise RuntimeError('Ascended pulse anchor missing')
 s=s.replace(needle2,insert2)
p.write_text(s)

# Localization updates.
lang=RP/'texts/en_US.lang';ls=lang.read_text()
extra='''entity.gravebound:soul_reaver.name=Soul Reaver
entity.gravebound:crypt_chariot.name=Crypt Chariot
entity.gravebound:plague_hierophant.name=Plague Hierophant
entity.gravebound:archlich.name=Archlich
'''
if 'entity.gravebound:soul_reaver.name=' not in ls:lang.write_text(ls.rstrip()+'\n'+extra)

(ROOT/'CHANGELOG_v2.42.13.md').write_text('''# v2.42.13 — The Sepulchral Host

Adds the second four-unit expansion: Soul Reaver, Crypt Chariot, Plague Hierophant and Archlich.

- Soul Reaver: distinct mounted executioner rig with hooked scythe, skeletal barding, hanging soul reliquary and weakened-prey hunting pulse.
- Crypt Chariot: one composite siege entity with two spectral draft steeds, a coffin-armoured carriage, spoked wheels, driver, war banner and mounted necrotic ballista.
- Plague Hierophant: asymmetric plague-priest silhouette with a beaked death mask, bell mantle, animated censer chain and plague standard; applies poison, weakness and slowing.
- Archlich: sovereign floating mage with a four-arm silhouette, tall crown, orbiting soul crystals and area void magic; uses flight navigation and ranged attack behavior.

Each has its own behavior/client entity, four material atlases, four rank models, seven physically differentiated evolution models, dedicated animations, summon recipe/cost registration, ownership/follow integration, role classification, formation dimensions, and localization. Existing entity IDs are retained.

All new magic/impact effects reuse particle identifiers already shipped by the Resource Pack. Runtime caveat: the geometry preview is not the Bedrock renderer; in-game AI, projectiles, flight paths, chariot wheel animation, mount gait, balance and Android rendering still need user testing.
''')

# Regression tests for ownership/render/geometry/animation/role/behavior contracts.
(ROOT/'tests'/'test_sep ulchral_host.py').write_text('') if False else None
(ROOT/'tests'/'test_sep ulchral_host.py'.replace(' ', '')).write_text('''import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NEW={"soul_reaver","crypt_chariot","plague_hierophant","archlich"}
def read(p): return json.loads(p.read_text())
def test_behavior_client_entity_pairs_and_follow_contract():
 for n in NEW:
  b=read(ROOT/f"src/BP/entities/{n}.json")["minecraft:entity"]
  c=read(ROOT/f"src/RP/entity/{n}.entity.json")["minecraft:client_entity"]["description"]
  assert b["description"]["identifier"]==c["identifier"]==f"gravebound:{n}"
  assert "minecraft:tameable" in b["components"] and "gravebound:enable_follow_owner" in b["events"]
  assert set(c["render_controllers"])=={"controller.render.gravebound","controller.render.gravebound_evolution"}
def test_each_species_has_four_rank_and_seven_distinct_evolution_meshes():
 for n in NEW:
  base=read(ROOT/f"src/RP/models/entity/{n}.geo.json")["minecraft:geometry"]
  evo=read(ROOT/f"src/RP/models/entity/{n}_evolution.geo.json")["minecraft:geometry"]
  assert len(base)==4 and len(evo)==7
  sig={json.dumps([(b["name"],b.get("parent"),b.get("cubes",[])) for b in g["bones"]],sort_keys=True) for g in evo}
  assert len(sig)==7
  for g in base+evo: assert sum(len(b.get("cubes",[])) for b in g["bones"])>=35
  assert len({g["description"]["identifier"] for g in base+evo})==11
def test_new_skeletons_are_archetype_specific():
 expected={"soul_reaver":{"steed_body","rider_helm","scythe","mantle","soul_reliquary"},"crypt_chariot":{"steed_l_body","steed_r_body","wheel_l","wheel_r","chariot_coffin","launcher_arm","banner"},"plague_hierophant":{"beak","censer_chain","censer","bell_l","plague_staff"},"archlich":{"crown","upper_arm_l","upper_arm_r","lower_arm_l","lower_arm_r","halo","orb_top"}}
 for n,required in expected.items():
  for g in read(ROOT/f"src/RP/models/entity/{n}.geo.json")["minecraft:geometry"]:
   names={b["name"] for b in g["bones"]};assert required<=names,(n,required-names)
def test_registration_assets_animations_and_ai():
 s=(ROOT/"src/BP/scripts/main.js").read_text(); a=read(ROOT/"src/RP/animations/gravebound.animation.json")["animations"]
 for n in NEW:
  assert f'id:"{n}"' in s and f'gravebound:{n}' in s
  assert (ROOT/f"src/RP/textures/entity/{n}_forms/standard.png").exists()
  c=read(ROOT/f"src/RP/entity/{n}.entity.json")["minecraft:client_entity"]["description"]
  for aid in c["animations"].values(): assert aid in a
  for alias,path in c["textures"].items(): assert (ROOT/"src/RP"/(path+".png")).exists(),(n,alias,path)
  for alias,gid in c["geometry"].items(): assert any(g["description"]["identifier"]==gid for f in (ROOT/"src/RP/models/entity").glob("*.geo.json") for g in read(f)["minecraft:geometry"]),(n,alias,gid)
def test_specialized_roles_and_flight():
 s=(ROOT/"src/BP/scripts/main.js").read_text()
 assert 'if(id==="grave_lancer"||id==="soul_reaver")return "skirmisher";' in s
 assert 'if(id==="crypt_chariot")return "artillery";' in s
 assert 'if(id==="plague_hierophant"||id==="archlich")return "hexer";' in s
 a=read(ROOT/"src/BP/entities/archlich.json")["minecraft:entity"]["components"]
 assert all(k in a for k in ("minecraft:can_fly","minecraft:movement.fly","minecraft:navigation.fly","minecraft:behavior.random_fly","minecraft:behavior.ranged_attack"))
 c=read(ROOT/"src/BP/entities/crypt_chariot.json")["minecraft:entity"]["components"]
 assert "minecraft:shooter" in c and "minecraft:behavior.ranged_attack" in c and c["minecraft:collision_box"]["width"]>=3
''')
print('Second wave model, texture, animation, client, behavior and script registration built.')
