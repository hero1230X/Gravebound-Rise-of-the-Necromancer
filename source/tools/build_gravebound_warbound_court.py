from __future__ import annotations
import json, math, random
from pathlib import Path
from PIL import Image, ImageDraw
ROOT=Path(__file__).resolve().parents[1]
RP=ROOT/'src'/'RP'; BP=ROOT/'src'/'BP'
GEO=RP/'models'/'entity'; TEX=RP/'textures'/'entity'; CLIENT=RP/'entity'

PALETTES={
 'dread_cavalier':{
  'standard':[(15,18,29),(37,43,59),(68,78,103),(156,121,67),(183,176,157),(44,26,43),(66,217,217),(57,42,39),(91,125,151),(48,28,49),(72,155,163),(190,202,213),(35,27,43),(81,81,91),(194,156,91),(24,30,40)],
  'spectral':[(13,27,41),(27,55,72),(49,100,119),(127,179,184),(188,214,210),(19,47,61),(70,235,247),(49,72,75),(64,165,177),(23,74,88),(67,214,226),(197,230,231),(18,42,56),(56,90,100),(151,218,220),(17,36,49)],
  'royal':[(24,17,36),(53,34,65),(89,57,103),(204,159,80),(204,191,163),(47,22,54),(91,226,220),(72,42,42),(144,104,170),(72,32,71),(123,173,184),(225,212,184),(36,18,48),(95,63,72),(232,192,111),(35,24,49)],
  'corrupted':[(24,16,28),(55,30,44),(91,40,62),(158,91,61),(159,139,123),(47,22,35),(255,75,103),(63,35,36),(156,57,86),(130,24,57),(180,69,99),(200,171,157),(45,18,35),(98,49,51),(206,126,78),(29,20,31)]},
 'grave_lancer':{
  'standard':[(17,23,35),(34,52,69),(59,90,111),(130,162,174),(184,194,196),(38,43,61),(62,220,237),(54,52,48),(91,143,173),(39,52,73),(91,201,218),(206,221,222),(25,36,52),(70,88,103),(151,190,201),(19,28,41)],
  'spectral':[(11,30,44),(23,62,79),(43,113,136),(106,191,202),(193,225,227),(18,55,69),(65,244,255),(38,81,91),(61,173,193),(19,82,101),(61,231,245),(211,241,240),(14,43,59),(45,99,114),(139,223,230),(15,41,55)],
  'royal':[(22,22,42),(42,51,83),(74,91,132),(206,173,102),(206,206,196),(34,38,68),(91,221,231),(57,52,53),(127,150,190),(47,43,80),(123,205,217),(225,231,220),(25,31,57),(66,81,112),(226,198,131),(23,29,51)],
  'corrupted':[(24,20,35),(54,34,55),(92,45,78),(155,98,83),(167,142,135),(45,28,51),(255,70,115),(65,43,43),(148,67,103),(117,31,69),(191,79,125),(205,174,166),(39,22,44),(92,55,66),(203,126,104),(32,23,38)]},
 'grave_arcanist':{
  'standard':[(19,17,34),(39,35,66),(75,61,119),(151,119,188),(191,180,205),(45,27,61),(167,94,255),(64,43,53),(126,89,187),(66,35,95),(132,108,211),(206,198,219),(34,20,57),(87,64,94),(190,157,221),(23,20,42)],
  'spectral':[(12,31,48),(26,59,82),(53,101,143),(104,166,206),(190,222,232),(19,50,71),(80,225,255),(44,75,83),(74,172,219),(23,79,112),(87,218,249),(204,235,240),(14,43,64),(48,94,120),(149,210,235),(15,34,52)],
  'royal':[(28,18,47),(61,35,94),(100,60,147),(210,164,93),(213,197,170),(54,24,74),(199,126,255),(74,42,54),(156,99,204),(90,34,112),(171,128,229),(233,215,189),(40,17,67),(107,57,115),(238,193,114),(36,21,55)],
  'corrupted':[(28,14,34),(68,24,59),(112,35,85),(177,72,107),(173,143,144),(58,19,52),(255,53,124),(76,34,50),(177,51,126),(130,18,74),(207,58,143),(208,163,179),(48,12,47),(107,41,70),(222,120,116),(35,17,39)]},
 'soulweaver':{
  'standard':[(14,26,38),(30,57,75),(61,107,126),(143,184,189),(198,216,211),(26,61,74),(91,244,223),(47,66,66),(81,158,164),(31,86,94),(113,220,211),(214,237,229),(19,43,57),(56,97,102),(176,220,197),(17,34,47)],
  'spectral':[(12,35,49),(22,73,89),(46,128,143),(101,201,194),(207,239,228),(18,65,75),(76,255,234),(36,84,85),(61,190,181),(17,102,109),(79,241,221),(223,249,237),(13,49,62),(44,114,119),(148,231,211),(13,41,53)],
  'royal':[(20,29,47),(44,65,90),(79,115,139),(200,176,114),(220,218,194),(35,58,70),(124,247,218),(56,70,70),(122,173,177),(42,81,100),(157,220,207),(239,228,196),(24,46,62),(74,112,119),(236,208,139),(23,39,53)],
  'corrupted':[(25,19,36),(55,33,59),(92,49,82),(158,100,121),(183,153,164),(48,28,51),(255,91,153),(68,40,53),(149,72,124),(116,35,81),(191,82,151),(211,173,184),(40,20,44),(90,49,74),(207,128,143),(32,22,39)]}
}
STYLES=['standard','spectral','royal','corrupted']
FORMS=[('standard','standard'),('spectral','ascendant'),('royal','ascendant'),('corrupted','ascendant'),('spectral','exalted'),('royal','exalted'),('corrupted','exalted')]

def uv(mat):
 x=(mat%4)*64+5; y=(mat//4)*64+5
 return {f:{'uv':[x,y],'uv_size':[54,54]} for f in ('north','south','east','west','up','down')}
class M:
 def __init__(self,species,style,stage,ident):
  self.species=species; self.style=style; self.stage=stage; self.ident=ident; self.b=[]; self.d={}
 def bone(self,n,p,parent='root'):
  q={'name':n,'pivot':[round(float(a),3) for a in p],'cubes':[]}
  if parent:q['parent']=parent
  self.b.append(q); self.d[n]=q
 def cube(self,n,o,z,mat,rot=None,pivot=None,inflate=0):
  c={'origin':[round(float(v),3) for v in o],'size':[round(float(v),3) for v in z],'uv':uv(mat)}
  if rot is not None:c.update(rotation=[round(float(v),3) for v in rot],pivot=[round(float(v),3) for v in (pivot or [o[i]+z[i]/2 for i in range(3)])])
  if inflate:c['inflate']=inflate
  self.d[n]['cubes'].append(c)
 def rod(self,n,a,b,w,d,mat):
  # Full 3-D beam: local Y is aimed along the endpoint vector (including depth).
  ax,ay,az=a; bx,by,bz=b; dx=bx-ax; dy=by-ay; dz=bz-az
  length=math.sqrt(dx*dx+dy*dy+dz*dz); cx=(ax+bx)/2; cy=(ay+by)/2; cz=(az+bz)/2
  beta=math.degrees(math.asin(max(-1,min(1,dz/max(length,1e-6)))))
  alpha=math.degrees(math.atan2(-dx,dy))
  self.cube(n,[cx-w/2,cy-length/2,cz-d/2],[w,length,d],mat,[beta,0,alpha],[cx,cy,cz])
 def build(self):
  sp=self.species; s=self.style; stage=self.stage; spectral=s=='spectral'; royal=s=='royal'; corrupt=s=='corrupted'; exalt=stage=='exalted'; asc=stage=='ascendant'
  metal=0 if not spectral else 1; plate=2 if royal else (1 if spectral else 13); trim=3 if royal else (10 if spectral else 8); soul=6; bone=4; cloth=5; accent=9 if corrupt else (10 if spectral else (14 if royal else 8)); silver=11
  self.bone('root',(0,0,0),None)
  if sp in ('dread_cavalier','grave_lancer'):
   self.bone('mount_body',(0,13,1)); self.bone('mount_neck',(0,17,-7),'mount_body'); self.bone('mount_head',(0,24,-13),'mount_neck'); self.bone('mount_mane',(0,22,-8),'mount_neck'); self.bone('mount_tail',(0,14,10),'mount_body')
   for n,p in [('horse_front_l',(-4,12,-6)),('horse_front_r',(4,12,-6)),('horse_rear_l',(-4,12,7)),('horse_rear_r',(4,12,7))]: self.bone(n,p,'mount_body')
   self.bone('barding',(0,14,1),'mount_body'); self.bone('saddle',(0,18,0),'mount_body'); self.bone('rider_hips',(0,21,0)); self.bone('rider_leg_l',(-5,19,0),'rider_hips'); self.bone('rider_leg_r',(5,19,0),'rider_hips'); self.bone('rider_torso',(0,27,0),'rider_hips'); self.bone('rider_helm',(0,39,-1),'rider_torso'); self.bone('rider_cloak',(0,28,4),'rider_torso'); self.bone('rider_arm_l',(-5,29,0),'rider_torso'); self.bone('rider_arm_r',(5,29,0),'rider_torso'); self.bone('lance',(7,29,-6),'rider_arm_r'); self.bone('shield',(-8,29,-1),'rider_arm_l')
   # Horse anatomy and barding
   self.cube('mount_body',[-6.4,8,-16],[12.8,10,31],metal if sp=='dread_cavalier' else 1)
   self.cube('mount_body',[-6.0,13,-14],[12,5,26],plate)
   self.cube('mount_body',[-6.6,10,-16],[13.2,7,9],metal)
   self.cube('mount_body',[-6.4,10,3],[12.8,7,10],metal)
   self.cube('mount_neck',[-4.2,12,-25],[8.4,16,12],metal,[-17,0,0],[0,19,-18])
   self.cube('mount_neck',[-4.4,17,-24],[8.8,7,8],plate,[-18,0,0],[0,21,-20])
   self.cube('mount_head',[-3.4,17,-32],[6.8,9,9],plate)
   self.cube('mount_head',[-3.0,15.5,-38],[6,4.5,8],metal)
   self.cube('mount_head',[-3.1,22,-35],[6.2,2,3],trim)
   self.cube('mount_head',[-3.0,18,-39],[6,1.3,2],bone)
   self.cube('mount_head',[-2.9,22,-37],[1.6,1.0,.8],soul)
   self.cube('mount_head',[1.3,22,-37],[1.6,1.0,.8],soul)
   self.rod('mount_head',(-2.2,24,-30),(-3.6,32,-32),1.1,1.1,bone if not corrupt else accent)
   self.rod('mount_head',(2.2,24,-30),(3.6,32,-32),1.1,1.1,bone if not corrupt else accent)
   self.rod('mount_head',(-2.0,23,-32),(-3.0,28,-37),.85,.85,trim)
   self.rod('mount_head',(2.0,23,-32),(3.0,28,-37),.85,.85,trim)
   self.cube('mount_mane',[-4.2,22,-25],[8.4,4,16],cloth)
   for i in range(9):self.cube('mount_mane',[-4.0+i*1.0,18,-26-i*.35],[.72,12,1.4],accent,[-12,0,(i-4)*2],[-4+i,24,-25-i*.35])
   self.cube('mount_tail',[-1.2,5,9],[2.4,10,2.4],cloth,[0,0,-13],[0,13,9])
   for n,sgn,front in [('horse_front_l',-1,True),('horse_front_r',1,True),('horse_rear_l',-1,False),('horse_rear_r',1,False)]:
    z=-11 if front else 11; x=sgn*4.2
    self.cube(n,[x-1.15,0.5,z-1.5],[2.3,11,3.0],metal)
    self.cube(n,[x-1.45,5.8,z-1.8],[2.9,4.8,3.6],plate,[8*sgn,0,0],[x,8,z])
    self.cube(n,[x-1.5,0.4,z-2.5],[3.0,2.2,4.0],silver)
    self.cube(n,[x-.4,3.0,z-2.7],[.8,4.8,.5],trim)
   # Broad barding on the knight; slighter scaled barding for the lance horse.
   if sp=='dread_cavalier':
    self.cube('barding',[-6.7,11,-8],[13.4,8,15],plate)
    self.cube('barding',[-7,14,-8.5],[14,3,13],trim)
    self.cube('barding',[-7.2,9.5,-10],[14.4,3,4],metal)
    self.cube('barding',[-7.4,11,-10.5],[14.8,1.2,3],silver)
    self.cube('barding',[-7.0,12.2,-5.5],[1.4,6.2,14],metal)
    self.cube('barding',[5.6,12.2,-5.5],[1.4,6.2,14],metal)
    self.cube('barding',[-7.4,15,-4.5],[14.8,1.3,10],plate)
    self.cube('barding',[-7.6,12,-9.2],[15.2,2.2,2],trim)
    for xx in (-5.8,-3.0,0,3.0,5.8):
     self.cube('barding',[xx-.28,12.2,-10.6],[.56,3.4,.4],silver)
    for x in (-5.5,5.5):
     self.rod('barding',(x,15,-4),(x*1.15,19,-7),1.0,1.0,accent)
    # rider's fortress silhouette
    self.cube('rider_hips',[-4.4,20,-3],[8.8,5,7],metal); self.cube('rider_hips',[-5,21,-4],[10,2,8],plate)
    self.cube('rider_torso',[-5.4,25,-3],[10.8,11,7],metal)
    self.cube('rider_torso',[-5.8,27,-5],[11.6,8,3],plate)
    self.cube('rider_torso',[-3.7,28,-6.2],[7.4,5,1.5],trim)
    self.cube('rider_torso',[-1.1,28,-7.1],[2.2,4.5,0.7],soul)
    self.cube('saddle',[-6.1,17,-5],[12.2,3,12],trim);self.cube('saddle',[-6.5,15.7,-4],[13,1.4,10],cloth)
    for side in (-1,1):
     leg='rider_leg_l' if side<0 else 'rider_leg_r'
     self.cube(leg,[side*4.3-1.8,13,-5],[3.6,8,6],metal,[0,0,side*12],[side*5,19,-1])
     self.cube(leg,[side*5.3-1.6,9,-7],[3.2,7,5],plate,[0,0,side*8],[side*5.3,13,-4])
     self.cube(leg,[side*5.6-1.8,8,-8],[3.6,2,7],trim)
     self.cube(leg,[side*6.0-0.55,13,-2],[1.1,6,1],accent)
    for x in (-1,1):
     self.cube('rider_torso',[x*4.1-1.5,26,-4],[3,8,5],plate,[0,0,x*12],[x*4,30,-2])
     self.rod('rider_torso',(x*4,33,-2),(x*6.5,37,0),1.5,1.6,accent)
    self.cube('rider_helm',[-3.4,36,-3],[6.8,7,6],metal)
    self.cube('rider_helm',[-3.7,39,-4.7],[7.4,2,2],trim)
    self.cube('rider_helm',[-2.1,37,-6.2],[4.2,1,1],soul)
    self.rod('rider_helm',(0,42,-1),(0,49,1),1.1,1.2,bone if not corrupt else accent)
    self.cube('rider_cloak',[-6,25,3.4],[12,12,1.0],cloth)
    self.cube('rider_cloak',[-6.8,13,4],[5,12,0.8],cloth,[0,0,-10],[-4,21,4]); self.cube('rider_cloak',[1.8,12,4],[5,13,0.8],cloth,[0,0,10],[4,21,4])
    self.cube('rider_arm_l',[-9,27,-1],[4,7,4],plate); self.cube('rider_arm_r',[5,27,-1],[4,7,4],plate)
    self.cube('shield',[-13,24,-3],[2,10,7],metal); self.cube('shield',[-13.5,26,-4],[1,6,5],trim); self.rod('shield',(-13,33,-3),(-13,36,-3),1,1,soul)
    self.rod('lance',(7,29,-5),(9,36,-22),1.2,1.1,metal); self.rod('lance',(9,36,-22),(10,40,-30),1.8,1.6,trim); self.rod('lance',(8.6,34,-19),(11,37,-20),0.6,0.8,soul)
    for y in (27,30,33):self.cube('lance',[8,y,-12],[1.8,.55,1.3],trim)
   else:
    # High, slim cavalry profile, forward lance and cloth pennon
    self.cube('barding',[-5.5,12,-7],[11,6,14],1); self.cube('barding',[-5.8,14,-8],[11.6,2,13],trim)
    self.cube('barding',[-5.2,8,-10],[10.4,3,4],plate)
    self.cube('rider_hips',[-3.2,20,-2],[6.4,3.5,6],metal)
    self.cube('rider_torso',[-3.7,25,-2],[7.4,10,5],metal); self.cube('rider_torso',[-4,27,-4],[8,6,2],plate)
    self.cube('rider_torso',[-1.3,29,-5.2],[2.6,3,0.8],soul)
   self.cube('saddle',[-5.4,17,-4],[10.8,2.5,10],trim);self.cube('saddle',[-5.8,15.8,-3],[11.6,1.2,8],cloth)
   for side in (-1,1):
    leg='rider_leg_l' if side<0 else 'rider_leg_r'
    self.cube(leg,[side*3.8-1.4,13,-4],[2.8,8,5],metal,[0,0,side*10],[side*4.4,18,-1])
    self.cube(leg,[side*4.9-1.3,9,-6],[2.6,7,4],plate,[0,0,side*7],[side*4.9,13,-3])
    self.cube(leg,[side*5.1-1.4,8,-7],[2.8,2,6],trim)
    self.cube('rider_helm',[-2.6,35,-2],[5.2,7,4.8],plate); self.cube('rider_helm',[-2.8,38,-3.8],[5.6,1.4,1.4],trim)
    self.rod('rider_helm',(0,40,-1),(0,47,-3),0.8,0.8,accent)
    self.cube('rider_cloak',[-4.7,21,3.1],[9.4,11,.7],cloth)
    self.cube('rider_cloak',[-5.2,10,3.6],[3.4,12,.6],cloth,[0,0,-9],[-3.6,20,3.6]); self.cube('rider_cloak',[1.7,10,3.6],[3.4,12,.6],cloth,[0,0,9],[3.6,20,3.6])
    self.cube('rider_arm_l',[-6.5,27,-1],[2.5,6,3],plate); self.cube('rider_arm_r',[4,27,-1],[2.5,6,3],plate)
    self.rod('lance',(5.5,29,-4),(7,37,-22),.75,.75,metal); self.rod('lance',(7,37,-22),(8,40,-28),1.2,1.2,trim)
    self.cube('lance',[6.2,33,-14],[.9,6,1],soul,[0,0,-4],[6.6,36,-14])
    self.cube('shield',[-9,26,-2],[2,7,4],plate); self.cube('shield',[-9.4,27,-3],[.7,4.5,2.8],trim)
    self.cube('rider_cloak',[4,33,4],[7,7,.6],accent,[0,0,-12],[6,36,4])
   # Evolution identity additions visibly alter each mounted silhouette
   if spectral:
    for side in (-1,1):
     self.rod('barding',(side*5,17,2),(side*10,24,6),1.6,1.2,10); self.rod('barding',(side*10,24,6),(side*14,19,8),1.1,.8,6)
   if royal:
    self.cube('barding',[-7,18,-5],[14,2,8],14); self.rod('rider_helm',(-3,42,0),(-6,48,1),1,1,3); self.rod('rider_helm',(3,42,0),(6,48,1),1,1,3)
   if corrupt:
    for side in (-1,1):self.rod('mount_neck',(side*3,19,-12),(side*7,28,-15),1.7,1.4,9)
    self.cube('mount_body',[-7,13,7],[14,2,7],12)
   if exalt:
    self.rod('rider_helm',(-4,42,0),(-9,50,3),1,1,accent); self.rod('rider_helm',(4,42,0),(9,50,3),1,1,accent)
    self.cube('rider_torso',[-1.5,28,-7.8],[3,6,.8],soul)
  elif sp=='grave_arcanist':
   for n,p,parent in [('robe_body',(0,22,0),'root'),('mage_torso',(0,28,0),'robe_body'),('hood',(0,39,0),'mage_torso'),('staff',(8,25,-4),'root'),('cloak',(0,26,4),'robe_body'),('sleeve_l',(-6,28,0),'mage_torso'),('sleeve_r',(6,28,0),'mage_torso'),('soul_core',(0,27,-6),'mage_torso'),('orb_l',(-10,33,1),'root'),('orb_r',(10,36,1),'root'),('sigil',(0,44,3),'root')]:self.bone(n,p,parent)
   self.cube('robe_body',[-7,5,-3],[14,20,6],cloth);self.cube('robe_body',[-8,9,-4],[16,3,2],plate);self.cube('robe_body',[-6,7,-5.2],[12,2,1],trim)
   for side in (-1,1):
    self.cube('robe_body',[side*3.8-1.2,1,-3],[2.4,7,5],cloth,[0,0,side*8],[side*4,8,0]);self.cube('robe_body',[side*3.5-1.0,5,-5.6],[2,9,1],plate,[0,0,side*4],[side*4,9,-5])
    self.rod('robe_body',(side*4,7,-5),(side*5,1,-5.5),.7,.6,accent)
   self.cube('mage_torso',[-4.8,25,-3],[9.6,11,6],metal); self.cube('mage_torso',[-5,28,-4.8],[10,7,2],plate);self.cube('mage_torso',[-2.5,27,-6],[5,5,1.3],trim);self.cube('soul_core',[-1.6,28,-7.2],[3.2,3.2,1],soul)
   self.cube('hood',[-4.5,35,-3],[9,8,6],cloth);self.cube('hood',[-3.2,37,-5],[6.4,5,2],metal);self.cube('hood',[-2.3,37,-6.3],[4.6,1,1],soul);self.rod('hood',(-4,41,-1),(-7,45,1),1.3,1.2,accent);self.rod('hood',(4,41,-1),(7,45,1),1.3,1.2,accent)
   self.cube('sleeve_l',[-9,25,-1],[3.8,9,4],plate);self.cube('sleeve_r',[5.2,25,-1],[3.8,9,4],metal);self.cube('sleeve_l',[-9.3,24,-3],[4.4,2,3],trim);self.cube('sleeve_r',[4.9,24,-3],[4.4,2,3],trim)
   self.rod('staff',(8,4,-4),(8,38,-4),1.0,1.0,metal);self.rod('staff',(8,36,-4),(8,42,-4),2.3,2.3,trim);self.cube('staff',[6.8,39,-5.5],[2.4,3,3],soul);self.rod('staff',(6.5,38,-4),(4,43,-4),.75,.75,accent);self.rod('staff',(9.5,38,-4),(12,43,-4),.75,.75,accent)
   self.cube('cloak',[-6,21,3.4],[12,16,.8],cloth);self.cube('cloak',[-7,9,4],[5,13,.6],cloth,[0,0,-12],[-4,17,4]);self.cube('cloak',[2,8,4],[5,14,.6],cloth,[0,0,12],[4,16,4])
   for n,x,y in [('orb_l',-10,33),('orb_r',10,36)]:self.cube(n,[x-1.3,y-1.3,-1],[2.6,2.6,2.6],soul);self.cube(n,[x-.5,y-.5,-2],[1,1,1],silver)
   self.rod('sigil',(-7,44,3),(0,50,3),.8,.8,trim);self.rod('sigil',(0,50,3),(7,44,3),.8,.8,trim);self.cube('sigil',[-1,45,1],[2,3,2],soul)
   if spectral:
    for side in (-1,1):self.rod('cloak',(side*5,28,4),(side*14,37,5),1.4,1.0,10);self.rod('cloak',(side*14,37,5),(side*17,30,5),1.0,.7,6)
   if royal:
    for x in (-3,0,3):self.rod('hood',(x,42,-1),(x*1.8,49,0),.8,.8,14)
   if corrupt:self.cube('mage_torso',[3.4,22,-5],[3,9,1],12,[0,0,12],[4,26,-5]);self.rod('sigil',(-5,45,2),(-9,51,4),1.1,1,9)
   if exalt:self.cube('sigil',[-2,48,1],[4,1,1],soul);self.rod('sigil',(-9,42,3),(0,53,3),.8,.7,accent);self.rod('sigil',(0,53,3),(9,42,3),.8,.7,accent)
  else: # Soulweaver
   for n,p,parent in [('veil_body',(0,26,0),'root'),('veil_hood',(0,40,0),'veil_body'),('veil_collar',(0,33,-1),'veil_body'),('veil_left',(-6,27,2),'veil_body'),('veil_right',(6,27,2),'veil_body'),('veil_tail_l',(-5,13,3),'root'),('veil_tail_r',(5,13,3),'root'),('halo',(0,46,2),'root'),('core',(0,28,-5),'veil_body'),('orb_l',(-12,34,0),'root'),('orb_r',(12,34,0),'root'),('orb_top',(0,51,0),'root')]:self.bone(n,p,parent)
   self.cube('veil_body',[-5.2,18,-3.2],[10.4,15,6.4],cloth);self.cube('veil_body',[-4.8,25,-4.5],[9.6,7,2.6],plate);self.cube('veil_body',[-3.8,26,-6],[7.6,5,1.4],trim);self.cube('core',[-1.9,27,-7.5],[3.8,3.8,1.1],soul)
   for side in (-1,1):
    panel='veil_left' if side<0 else 'veil_right'
    self.cube(panel,[side*4.0-1.7,5,2.8],[3.4,15,1.0],cloth,[0,0,side*18],[side*4,13,3])
    self.cube(panel,[side*5.2-1.1,9,2.1],[2.2,12,1.1],plate,[0,0,side*22],[side*5.2,15,3])
    self.rod(panel,(side*5,17,2),(side*9,11,4),.8,.7,accent)
   self.cube('veil_hood',[-4,36,-3],[8,8,6],cloth);self.cube('veil_hood',[-3,38,-5.2],[6,4,2],metal);self.cube('veil_hood',[-2,37,-6.3],[4,1,1],soul)
   self.cube('veil_collar',[-8,31,-3],[16,2,5],trim);self.rod('veil_collar',(-7,32,-4),(0,37,-5),1.0,1.0,silver);self.rod('veil_collar',(7,32,-4),(0,37,-5),1.0,1.0,silver)
   self.cube('veil_left',[-10,24,-1],[4,9,5],plate);self.cube('veil_right',[6,24,-1],[4,9,5],plate);self.cube('veil_left',[-11,22,-2],[5,2,4],trim);self.cube('veil_right',[6,22,-2],[5,2,4],trim)
   self.cube('veil_tail_l',[-10,2,3],[5,17,.65],cloth,[0,0,-20],[-7,13,3]);self.cube('veil_tail_r',[5,2,3],[5,17,.65],cloth,[0,0,20],[7,13,3]);self.cube('veil_tail_l',[-4,1,4],[3,13,.55],plate,[0,0,-8],[-3,8,4]);self.cube('veil_tail_r',[1,1,4],[3,13,.55],plate,[0,0,8],[3,8,4]);self.rod('veil_tail_l',(-7,5,4),(-15,-1,5),.8,.6,accent);self.rod('veil_tail_r',(7,5,4),(15,-1,5),.8,.6,accent)
   self.rod('halo',(-9,44,2),(-6,52,2),.8,.8,trim);self.rod('halo',(-6,52,2),(6,52,2),.8,.8,trim);self.rod('halo',(6,52,2),(9,44,2),.8,.8,trim);self.cube('halo',[-1.3,49,0],[2.6,2.6,1.1],soul)
   for n,x,y in [('orb_l',-12,34),('orb_r',12,34),('orb_top',0,51)]:self.cube(n,[x-1.5,y-1.5,-1],[3,3,2],soul);self.cube(n,[x-.6,y-.6,-2],[1.2,1.2,.8],silver)
   if spectral:
    for side in (-1,1):self.rod('veil_left' if side<0 else 'veil_right',(side*6,32,2),(side*14,39,3),1.4,.9,10);self.rod('veil_left' if side<0 else 'veil_right',(side*14,39,3),(side*20,32,3),1,.8,6)
   if royal:
    self.rod('halo',(-6,50,2),(0,58,2),1,.8,14);self.rod('halo',(0,58,2),(6,50,2),1,.8,14)
   if corrupt:
    self.rod('veil_tail_l',(-7,20,3),(-14,26,4),1.2,1,9);self.rod('veil_tail_r',(7,20,3),(14,26,4),1.2,1,9)
   if exalt:self.cube('core',[-2,26,-8],[4,5,1.4],soul);self.rod('halo',(-12,43,2),(0,58,2),.8,.7,accent);self.rod('halo',(0,58,2),(12,43,2),.8,.7,accent)
  # Stage accents change the rank silhouettes without recolouring alone.
  if stage in ('elite','champion','legendary'):
   extra=3 if stage=='elite' else 4 if stage=='champion' else 14
   if sp in ('dread_cavalier','grave_lancer'):
    self.rod('rider_helm',(-3,42,0),(-6,47+(stage=='legendary')*3,1),1.0,1.0,extra);self.rod('rider_helm',(3,42,0),(6,47+(stage=='legendary')*3,1),1.0,1.0,extra)
   else:
    self.rod('halo' if sp=='soulweaver' else 'sigil',(-6,44,3),(-11,50,3),1,1,extra);self.rod('halo' if sp=='soulweaver' else 'sigil',(6,44,3),(11,50,3),1,1,extra)
  if exalt:self.bone('ascension_aura',(0,30,7));self.cube('ascension_aura',[-.5,18,7],[1,22,.6],soul)
  height=5.7 if sp in ('dread_cavalier','grave_lancer') else 5.4
  width=6.0 if sp=='dread_cavalier' else (5.2 if sp=='grave_lancer' else 4.2)
  return {'description':{'identifier':self.ident,'texture_width':256,'texture_height':256,'visible_bounds_width':width,'visible_bounds_height':height,'visible_bounds_offset':[0,1.2,0]},'bones':self.b}

def atlas(species,style,path):
 palette=PALETTES[species][style]; im=Image.new('RGBA',(256,256),(0,0,0,255)); d=ImageDraw.Draw(im); rng=random.Random(species+style)
 for i,c in enumerate(palette):
  x=(i%4)*64;y=(i//4)*64;d.rectangle((x,y,x+63,y+63),fill=(*c,255))
  # painted material grain and edge wear
  for _ in range(500):
   xx=rng.randint(x+2,x+61); yy=rng.randint(y+2,y+61); v=rng.choice([-24,-14,-7,8,13,22]); cc=tuple(max(0,min(255,a+v)) for a in c)+(255,);d.point((xx,yy),fill=cc)
  if i in (0,1,2,3,8,9,10,11,13,14):
   d.line((x+4,y+4,x+59,y+4),fill=tuple(min(255,a+46) for a in c)+(255,),width=2)
   for px,py in ((10,12),(52,15),(13,52),(50,48)):d.ellipse((x+px-2,y+py-2,x+px+2,y+py+2),fill=tuple(min(255,a+60) for a in c)+(255,))
  if i in (5,7,12):
   for yy in range(y+6,y+60,7):d.line((x+3,yy,x+60,yy),fill=tuple(min(255,a+18) for a in c)+(255,),width=1)
  if i==6:
   d.ellipse((x+12,y+12,x+52,y+52),outline=tuple(min(255,a+45) for a in c)+(255,),width=3);d.ellipse((x+22,y+22,x+42,y+42),outline=(240,255,255,255),width=2)
  if i==4:
   d.line((x+9,y+9,x+54,y+54),fill=tuple(max(0,a-28) for a in c)+(255,),width=1)
 path.parent.mkdir(parents=True,exist_ok=True);im.save(path)

# Build 20 base-entity-compatible geometry lines: four full rank rigs + seven evolution rigs each.
for species in PALETTES:
 for style in STYLES: atlas(species,style,TEX/f'{species}_forms'/f'{style}.png')
 forms=[]
 for stage in ('standard','elite','champion','legendary'):
  forms.append(M(species,'standard',stage,f'geometry.gravebound.{species}_{stage}' if stage!='standard' else f'geometry.gravebound.{species}').build())
 (GEO/f'{species}.geo.json').write_text(json.dumps({'format_version':'1.12.0','minecraft:geometry':forms},indent=2)+'\n')
 evo=[]
 for style,stage in FORMS:
  tail='standard' if stage=='standard' else f'{style}_{stage}'
  evo.append(M(species,style,stage,f'geometry.gravebound.{species}_evolution_{tail}').build())
 (GEO/f'{species}_evolution.geo.json').write_text(json.dumps({'format_version':'1.12.0','minecraft:geometry':evo},indent=2)+'\n')

# Animation set unique to each rig. Mounted units get a four-beat gallop; casters channel and hover.
anim_path=RP/'animations'/'gravebound.animation.json'
anim=json.loads(anim_path.read_text()); A=anim['animations']
def k(times,vals): return {str(t):v for t,v in zip(times,vals)}
for sp in PALETTES:
 if sp in ('dread_cavalier','grave_lancer'):
  A[f'animation.gravebound.{sp}.idle']={
   'loop':True,'animation_length':2.4,'bones':{
    'mount_body':{'position':k([0,.6,1.2,1.8,2.4],[[0,0,0],[0,.18,0],[0,0,0],[0,.18,0],[0,0,0]])},
    'mount_head':{'rotation':k([0,1.2,2.4],[[0,0,0],[1.5,0,0],[0,0,0]])},
    'rider_cloak':{'rotation':k([0,1.2,2.4],[[0,0,0],[0,0,2],[0,0,0]])}}}
  A[f'animation.gravebound.{sp}.move']={
   'loop':True,'animation_length':.8,'bones':{
    'mount_body':{'position':k([0,.2,.4,.6,.8],[[0,0,0],[0,.8,0],[0,0,0],[0,.8,0],[0,0,0]])},
    'horse_front_l':{'rotation':k([0,.2,.4,.6,.8],[[26,0,0],[-18,0,0],[-26,0,0],[18,0,0],[26,0,0]])},
    'horse_front_r':{'rotation':k([0,.2,.4,.6,.8],[[-18,0,0],[26,0,0],[18,0,0],[-26,0,0],[-18,0,0]])},
    'horse_rear_l':{'rotation':k([0,.2,.4,.6,.8],[[-24,0,0],[16,0,0],[24,0,0],[-16,0,0],[-24,0,0]])},
    'horse_rear_r':{'rotation':k([0,.2,.4,.6,.8],[[16,0,0],[-24,0,0],[-16,0,0],[24,0,0],[16,0,0]])},
    'rider_torso':{'rotation':k([0,.4,.8],[[0,0,0],[7,0,0],[0,0,0]])},
    'rider_cloak':{'rotation':k([0,.4,.8],[[0,0,0],[0,0,8],[0,0,0]])}}}
  A[f'animation.gravebound.{sp}.attack']={
   'loop':False,'animation_length':.65,'bones':{
    'lance':{'rotation':k([0,.16,.34,.65],[[0,0,0],[-8,0,0],[15,0,0],[0,0,0]])},
    'rider_torso':{'rotation':k([0,.16,.34,.65],[[0,0,0],[9,0,0],[-5,0,0],[0,0,0]])},
    'mount_head':{'rotation':k([0,.16,.34,.65],[[0,0,0],[12,0,0],[-8,0,0],[0,0,0]])}}}
  A[f'animation.gravebound.{sp}.hurt']={
   'loop':False,'animation_length':.5,'bones':{
    'rider_torso':{'rotation':k([0,.1,.25,.5],[[0,0,0],[-8,0,0],[5,0,0],[0,0,0]])},
    'mount_body':{'rotation':k([0,.1,.25,.5],[[0,0,0],[0,0,4],[0,0,-2],[0,0,0]])}}}
 else:
  body='veil_body' if sp=='soulweaver' else 'mage_torso'
  hood='veil_hood' if sp=='soulweaver' else 'hood'
  halo='halo' if sp=='soulweaver' else 'sigil'
  move_tail='veil_tail_l' if sp=='soulweaver' else 'cloak'
  attack_bone='veil_right' if sp=='soulweaver' else 'staff'
  A[f'animation.gravebound.{sp}.idle']={
   'loop':True,'animation_length':3,'bones':{
    body:{'position':k([0,1.5,3],[[0,0,0],[0,.25,0],[0,0,0]]),'rotation':k([0,1.5,3],[[0,0,0],[0,1.5,0],[0,0,0]])},
    hood:{'rotation':k([0,1.5,3],[[0,0,0],[0,-1.5,0],[0,0,0]])},
    halo:{'rotation':k([0,1.5,3],[[0,0,0],[0,12,0],[0,0,0]])}}}
  A[f'animation.gravebound.{sp}.move']={
   'loop':True,'animation_length':1.2,'bones':{
    body:{'position':k([0,.6,1.2],[[0,0,0],[0,.5,0],[0,0,0]])},
    move_tail:{'rotation':k([0,.6,1.2],[[0,0,0],[0,0,7],[0,0,0]])}}}
  A[f'animation.gravebound.{sp}.attack']={
   'loop':False,'animation_length':.9,'bones':{
    attack_bone:{'rotation':k([0,.2,.45,.9],[[0,0,0],[-12,0,0],[16,0,0],[0,0,0]])},
    body:{'rotation':k([0,.2,.45,.9],[[0,0,0],[0,-4,0],[0,5,0],[0,0,0]])}}}
  A[f'animation.gravebound.{sp}.hurt']={
   'loop':False,'animation_length':.5,'bones':{
    body:{'rotation':k([0,.1,.25,.5],[[0,0,0],[8,0,0],[-3,0,0],[0,0,0]])},
    hood:{'rotation':k([0,.1,.25,.5],[[0,0,0],[7,0,0],[-3,0,0],[0,0,0]])}}}
anim_path.write_text(json.dumps(anim,indent=2)+'\n')

# RP clients: new texture atlases and geometry identifiers, same shared render-controller contract.
basekeys=['default','elite','champion','legendary']
for sp in PALETTES:
 d=json.loads((CLIENT/'death_knight.entity.json').read_text()); desc=d['minecraft:client_entity']['description'];desc['identifier']=f'gravebound:{sp}'
 desc['textures']={'default':f'textures/entity/{sp}_forms/standard','elite':f'textures/entity/{sp}_forms/standard','champion':f'textures/entity/{sp}_forms/royal','legendary':f'textures/entity/{sp}_forms/royal','evolution_standard':'textures/entity/evolution/standard_armour','evolution_spectral':'textures/entity/evolution/spectral_armour','evolution_royal':'textures/entity/evolution/royal_armour','evolution_corrupted':'textures/entity/evolution/corrupted_armour'}
 # rank keys resolve to their own meshes; doctrine path keys resolve to champion/legendary meshes.
 geo={}
 geo['default']=f'geometry.gravebound.{sp}';geo['elite']=f'geometry.gravebound.{sp}_elite';geo['champion']=f'geometry.gravebound.{sp}_champion';geo['legendary']=f'geometry.gravebound.{sp}_legendary'
 for key in ['champion_ravager','champion_oathbreaker','champion_bastion','champion_grave_sentinel','champion_veil_stalker','champion_riftblade','champion_soul_sniper','champion_bone_ballista','champion_grave_cantor','champion_soul_shepherd','champion_harbinger','champion_plague_oracle']:
  geo[key]=geo['champion']
 for key in ['legendary_ravager','legendary_oathbreaker','legendary_bastion','legendary_grave_sentinel','legendary_veil_stalker','legendary_riftblade','legendary_soul_sniper','legendary_bone_ballista','legendary_grave_cantor','legendary_soul_shepherd','legendary_harbinger','legendary_plague_oracle']:
  geo[key]=geo['legendary']
 for key,tail in [('evolution_standard','standard'),('evolution_spectral_ascendant','spectral_ascendant'),('evolution_royal_ascendant','royal_ascendant'),('evolution_corrupted_ascendant','corrupted_ascendant'),('evolution_spectral_exalted','spectral_exalted'),('evolution_royal_exalted','royal_exalted'),('evolution_corrupted_exalted','corrupted_exalted')]:geo[key]=f'geometry.gravebound.{sp}_evolution_{tail}'
 desc['geometry']=geo;desc['animations']={a:f'animation.gravebound.{sp}.{a}' for a in ('idle','move','attack','hurt')}
 desc['scripts']={'animate':[{'idle':'query.modified_move_speed <= 0.02 && variable.attack_time <= 0.0'},{'move':'query.modified_move_speed > 0.02 && variable.attack_time <= 0.0'},{'attack':'variable.attack_time > 0.0'},{'hurt':'query.hurt_time > 0.0'}]}
 (CLIENT/f'{sp}.entity.json').write_text(json.dumps(d,indent=2)+'\n')

# BP entities: clone the complete lineage/follow event schema, then specialize combat identity.
for sp in PALETTES:
 template='bone_archer' if sp=='grave_arcanist' else 'death_knight'
 d=json.loads((BP/'entities'/f'{template}.json').read_text()); e=d['minecraft:entity'];e['description']['identifier']=f'gravebound:{sp}'
 c=e['components']; groups=e['component_groups']
 if sp=='dread_cavalier':
  hp,atk,mov,wid,hei,spd=186,23,.31,2.0,3.05,1.55
 elif sp=='grave_lancer':
  hp,atk,mov,wid,hei,spd=132,18,.37,1.8,3.0,1.85
 elif sp=='grave_arcanist':
  hp,atk,mov,wid,hei,spd=84,9,.24,1.15,2.8,0
 else:
  hp,atk,mov,wid,hei,spd=96,3,.25,1.25,2.9,0
 c['minecraft:health']={'value':hp,'max':hp};c['minecraft:attack']={'damage':atk};c['minecraft:movement']={'value':mov};c['minecraft:collision_box']={'width':wid,'height':hei};c['minecraft:follow_range']={'value':42}
 if sp in ('dread_cavalier','grave_lancer'):
  c['minecraft:behavior.melee_attack']={'priority':3,'speed_multiplier':spd,'track_target':True}
  c['minecraft:navigation.walk']={'can_path_over_water':True,'avoid_water':False,'can_pass_doors':False,'can_open_doors':False}
 elif sp=='grave_arcanist':
  c['minecraft:shooter']={'def':'minecraft:shulker_bullet','sound':'shoot'}
  c.pop('minecraft:behavior.ranged_attack',None)
  c['minecraft:behavior.ranged_attack']={'priority':3,'attack_interval_min':1.65,'attack_interval_max':2.15,'attack_radius':22,'swing':True}
  c['minecraft:attack']={'damage':8}
 else:
  c.pop('minecraft:behavior.nearest_attackable_target',None);c.pop('minecraft:behavior.melee_attack',None);c['minecraft:attack']={'damage':2}
  # keep a passive, escorting caster; support pulses are owned-unit logic.
 # Scale rank health and damage; preserve the shared event/variant interface.
 for key,stats in [('gravebound:elite',(round(hp*1.28),round(atk*1.15),mov*1.04,1)),('gravebound:champion',(round(hp*1.65),round(atk*1.33),mov*1.08,2)),('gravebound:legendary',(round(hp*2.1),round(atk*1.58),mov*1.12,3))]:
  if key in groups:
   H,D,MV,V=stats;g=groups[key];g['minecraft:health']={'value':H,'max':H};g['minecraft:attack']={'damage':max(2,D)};g['minecraft:movement']={'value':MV};g['minecraft:variant']={'value':V}
 # Doctrine variants retain same identity slots; evolve through separate geometry mark variants.
 (BP/'entities'/f'{sp}.json').write_text(json.dumps(d,indent=2)+'\n')

# Main script registration for summon, ownership, soul classification, role and formation clearances.
p=BP/'scripts'/'main.js';s=p.read_text()
old=' {id:"soul_colossus",name:"Soul Colossus",mana:225,rank:4,ritual:4,souls:{ancient:10,void:7,sovereign:3},desc:"Four-armed siege monolith with a ground-shattering pulse."}\n];'
new=' {id:"soul_colossus",name:"Soul Colossus",mana:225,rank:4,ritual:4,souls:{ancient:10,void:7,sovereign:3},desc:"Four-armed siege monolith with a ground-shattering pulse."},\n {id:"dread_cavalier",name:"Dread Cavalier",mana:110,rank:2,ritual:2,souls:{warrior:5,beast:4,ancient:2},desc:"Armoured shock cavalry. A barded warhorse and revenant rider break the enemy line with a crushing lance charge."},\n {id:"grave_lancer",name:"Grave Lancer",mana:138,rank:3,ritual:3,souls:{warrior:6,beast:5,arcane:3},desc:"Fast pursuit cavalry. A spectral lance pins priority targets while the rider sweeps around the flank."},\n {id:"grave_arcanist",name:"Grave Arcanist",mana:105,rank:2,ritual:2,souls:{arcane:6,raw:2,void:1},desc:"Offensive caster. Hurls homing soulfire bolts and weakens enemies before the infantry closes."},\n {id:"soulweaver",name:"Soulweaver",mana:136,rank:3,ritual:3,souls:{arcane:7,ancient:3,refined:1},desc:"Legion support mystic. Weaves regeneration and protective wards through nearby allied undead."}\n];'
if new not in s:
 assert old in s; s=s.replace(old,new)
s=s.replace('"gravebound:soul_devourer","gravebound:void_revenant"\n]);','"gravebound:soul_devourer","gravebound:void_revenant",\n  "gravebound:dread_cavalier","gravebound:grave_lancer","gravebound:grave_arcanist","gravebound:soulweaver"\n]);')
s=s.replace('if(id.includes("witch")||id.includes("evoker")||id.includes("blaze")||id.includes("ghast")||id.includes("soul_devourer"))return "arcane";','if(id.includes("witch")||id.includes("evoker")||id.includes("blaze")||id.includes("ghast")||id.includes("soul_devourer")||id.includes("grave_arcanist")||id.includes("soulweaver"))return "arcane";')
s=s.replace('"skeletal_thrall":1.35,"gravebound:bone_archer":2.15,','"gravebound:skeletal_thrall":1.35,"gravebound:bone_archer":2.15,') if False else s
s=s.replace('"gravebound:soul_devourer":2.35,"gravebound:void_revenant":2.35\n};','"gravebound:soul_devourer":2.35,"gravebound:void_revenant":2.35,\n  "gravebound:dread_cavalier":3.05,"gravebound:grave_lancer":3.0,"gravebound:grave_arcanist":2.8,"gravebound:soulweaver":2.9\n};')
s=s.replace('"gravebound:soul_devourer":1.7,"gravebound:void_revenant":1.55\n};','"gravebound:soul_devourer":1.7,"gravebound:void_revenant":1.55,\n  "gravebound:dread_cavalier":2.0,"gravebound:grave_lancer":1.8,"gravebound:grave_arcanist":1.15,"gravebound:soulweaver":1.25\n};')
s=s.replace('if(id==="bone_archer")return "artillery";','if(id==="bone_archer"||id==="grave_arcanist")return "artillery";\n  if(id==="soulweaver")return "support";\n  if(id==="grave_lancer")return "skirmisher";')
# Add archetype pulses before the final mutation pulse.
needle='    const imprint=JSON.parse(entity.getDynamicProperty("gravebound:imprint")||"{}");'
insert='''    if(id==="dread_cavalier"){
      const targets=hostileNear(entity,rank>=2?11:8).slice(0,rank>=3?6:4);
      if(targets.length){entity.addEffect("speed",55,{amplifier:rank>=2?2:1,showParticles:false});entity.addEffect("strength",55,{amplifier:rank>=3?1:0,showParticles:false});particle(entity.dimension,"wraith_flame",{x:entity.location.x,y:entity.location.y+1,z:entity.location.z});ringFX(entity.dimension,entity.location,rank>=3?4.5:3.2,16);for(const t of targets){t.applyDamage(Math.round((rank>=2?13:9)*scale),{cause:"entityAttack",damagingEntity:entity});t.addEffect("slowness",rank>=2?85:55,{amplifier:rank>=3?1:0,showParticles:false});particle(entity.dimension,"soul_lance",{x:t.location.x,y:t.location.y+0.9,z:t.location.z});}}
    }else if(id==="grave_lancer"){
      const t=hostileNear(entity,rank>=2?20:15)[0];if(t){entity.addEffect("speed",75,{amplifier:rank>=3?3:2,showParticles:false});t.applyDamage(Math.round((rank>=2?15:10)*scale),{cause:"entityAttack",damagingEntity:entity});t.addEffect("slowness",rank>=2?100:65,{amplifier:1,showParticles:false});lineFX(entity.dimension,{x:entity.location.x,y:entity.location.y+1.6,z:entity.location.z-0.4},{x:t.location.x,y:t.location.y+0.9,z:t.location.z},12);particle(entity.dimension,"soul_lance",{x:t.location.x,y:t.location.y+1,z:t.location.z});}
    }else if(id==="grave_arcanist"){
      const targets=hostileNear(entity,rank>=2?24:19).slice(0,rank>=3?3:2);for(const t of targets){t.applyDamage(Math.round((rank>=2?9:6)*scale),{cause:"magic",damagingEntity:entity});t.addEffect("weakness",rank>=2?95:65,{amplifier:rank>=3?1:0,showParticles:false});t.addEffect("slowness",65,{amplifier:0,showParticles:false});lineFX(entity.dimension,{x:entity.location.x,y:entity.location.y+2,z:entity.location.z},{x:t.location.x,y:t.location.y+0.8,z:t.location.z},10);particle(entity.dimension,"soul_arc",{x:t.location.x,y:t.location.y+0.9,z:t.location.z});}particle(entity.dimension,"grave_rune",{x:entity.location.x,y:entity.location.y+2.1,z:entity.location.z});
    }else if(id==="soulweaver"){
      const allies=alliesNear(entity,rank>=3?13:10);for(const a of allies){a.addEffect("regeneration",rank>=3?125:90,{amplifier:rank>=3?1:0,showParticles:false});a.addEffect("resistance",rank>=3?95:65,{amplifier:rank>=3?1:0,showParticles:false});if(rank>=3)a.addEffect("absorption",75,{amplifier:0,showParticles:false});}particle(entity.dimension,"lich_crown",{x:entity.location.x,y:entity.location.y+2.2,z:entity.location.z});particle(entity.dimension,"soul_mote",{x:entity.location.x+0.5,y:entity.location.y+1.7,z:entity.location.z});if(rank>=2)ringFX(entity.dimension,entity.location,rank>=3?5.5:4,18);
    }
'''+needle
if insert not in s:
 assert needle in s; s=s.replace(needle,insert)
# Make the four new units participate in the species-specific evolved pulse layer too.
needle='function ascendedMissingSpeciesPulse(entity,id,rank,scale){\n  const legendary=rank>=3,dim=entity.dimension,pos=entity.location;'
rep=needle+'''\n  if(id==="grave_arcanist"){const foes=hostileNear(entity,legendary?28:22).slice(0,legendary?5:3);for(const t of foes){t.applyDamage(Math.round((legendary?15:11)*scale),{cause:"magic",damagingEntity:entity});t.addEffect("weakness",legendary?140:100,{amplifier:1,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+2,z:pos.z},{x:t.location.x,y:t.location.y+0.8,z:t.location.z},12);particle(dim,"void_rift",{x:t.location.x,y:t.location.y+0.8,z:t.location.z});}}\n  else if(id==="soulweaver"){for(const a of alliesNear(entity,legendary?16:13)){a.addEffect("regeneration",legendary?180:130,{amplifier:legendary?2:1,showParticles:false});a.addEffect("resistance",legendary?130:100,{amplifier:1,showParticles:false});a.addEffect("absorption",legendary?120:85,{amplifier:1,showParticles:false});}particle(dim,"lich_crown",{x:pos.x,y:pos.y+2.6,z:pos.z});ringFX(dim,pos,legendary?7:5.5,22);}\n  else if(id==="dread_cavalier"){entity.addEffect("speed",100,{amplifier:legendary?3:2,showParticles:false});for(const t of hostileNear(entity,legendary?12:10).slice(0,legendary?8:6)){t.applyDamage(Math.round((legendary?18:14)*scale),{cause:"entityAttack",damagingEntity:entity});t.addEffect("slowness",120,{amplifier:1,showParticles:false});particle(dim,"soul_lance",{x:t.location.x,y:t.location.y+1,z:t.location.z});}}\n  else if(id==="grave_lancer"){entity.addEffect("speed",120,{amplifier:legendary?4:3,showParticles:false});for(const t of hostileNear(entity,legendary?24:20).slice(0,legendary?4:2)){t.applyDamage(Math.round((legendary?20:16)*scale),{cause:"entityAttack",damagingEntity:entity});t.addEffect("slowness",130,{amplifier:2,showParticles:false});lineFX(dim,{x:pos.x,y:pos.y+1.5,z:pos.z},{x:t.location.x,y:t.location.y+1,z:t.location.z},14);}}'''
if rep not in s:
 assert needle in s; s=s.replace(needle,rep)
p.write_text(s)

# Changelog and focused structural tests.
(ROOT/'CHANGELOG_v2.42.12.md').write_text('''# v2.42.12 — Warbound Court expansion\n\nAdds four fully registered undead archetypes: Dread Cavalier, Grave Lancer, Grave Arcanist and Soulweaver. Cavalry are single-entity mounted composites with horse/rider geometry and gallop/charge animation rigs; this keeps ownership and command handling unified. The caster corps adds an offensive homing-soulbolt unit and a passive legion support unit whose owned-unit pulse applies regeneration and protective wards.\n\nEach new archetype has a dedicated model line, material atlas, four rank meshes, seven physically differentiated evolution meshes, individual animation IDs, client entity definition and behavior entity definition. Existing 16 identifiers are preserved.\n\nRuntime caveat: geometry and scripts are statically validated and preview-rendered from the Bedrock geometry JSON. Android Minecraft rendering, animation playback, combat balance and pathfinding still require in-game testing.\n''')
(ROOT/'tests'/'test_warbound_court.py').write_text('''import json\nfrom pathlib import Path\nROOT=Path(__file__).resolve().parents[1]\nNEW={"dread_cavalier","grave_lancer","grave_arcanist","soulweaver"}\ndef read(p): return json.loads(p.read_text())\ndef test_new_units_have_behavior_and_client_pairs():\n for n in NEW:\n  b=read(ROOT/f"src/BP/entities/{n}.json")["minecraft:entity"]\n  c=read(ROOT/f"src/RP/entity/{n}.entity.json")["minecraft:client_entity"]["description"]\n  assert b["description"]["identifier"]==c["identifier"]==f"gravebound:{n}"\n  assert "minecraft:tameable" in b["components"]\n  assert "gravebound:enable_follow_owner" in b["events"]\n  assert set(c["render_controllers"])=={"controller.render.gravebound","controller.render.gravebound_evolution"}\ndef test_models_are_species_specific_and_evolutions_are_not_palette_swaps():\n for n in NEW:\n  base=read(ROOT/f"src/RP/models/entity/{n}.geo.json")["minecraft:geometry"]\n  evo=read(ROOT/f"src/RP/models/entity/{n}_evolution.geo.json")["minecraft:geometry"]\n  assert len(base)==4 and len(evo)==7\n  assert len({g["description"]["identifier"] for g in base+evo})==11\n  sig={json.dumps([(b["name"],b.get("parent"),b.get("cubes",[])) for b in g["bones"]],sort_keys=True) for g in evo}\n  assert len(sig)==7\n  assert all(sum(len(b.get("cubes",[])) for b in g["bones"])>=30 for g in base+evo)\ndef test_registration_and_visual_assets_exist():\n s=(ROOT/"src/BP/scripts/main.js").read_text()\n for n in NEW:\n  assert f'gravebound:{n}' in s\n  assert f'id:"{n}"' in s\n  assert (ROOT/f"src/RP/textures/entity/{n}_forms/standard.png").exists()\n''')
print('Built 4 unit model/behavior/client/animation sets and script registration.')
