from pathlib import Path
import argparse, json, zipfile, hashlib, shutil, os, copy, math, sys
ROOT=Path(__file__).resolve().parent.parent.parent
parser=argparse.ArgumentParser(description="Apply Gravebound Dread Bastion R12 Pass 05 recovery corrections")
parser.add_argument("--bp-dir",type=Path,default=ROOT/"Behavior_Pack")
parser.add_argument("--rp-dir",type=Path,default=ROOT/"Resource_Pack")
args=parser.parse_args()
BP=args.bp_dir.resolve(); RP=args.rp_dir.resolve()

def load(p): return json.loads(Path(p).read_text())
def dump(p,d): Path(p).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')

bp_entity=BP/'entities/dread_bastion_base_preview.json'
d=load(bp_entity); d['minecraft:entity']['components'].pop('minecraft:knockback_resistance',None); dump(bp_entity,d)

attach_dir=RP/'attachables'
boneguard_names=['bone_guard_advanced_sword.json','bone_guard_standard_sword.json','bone_guard_advanced_shield.json','bone_guard_standard_shield.json','bone_guard_elite_sword.json','bone_guard_elite_shield.json']
for name in boneguard_names:
 p=attach_dir/name; d=load(p); desc=d['minecraft:attachable']['description']
 desc['materials']['enchanted']=desc['materials']['default']; desc['textures']['enchanted']=desc['textures']['default']; dump(p,d)

base_geom=load(RP/'models/entity/dread_bastion/dread_bastion_base.geo.json')['minecraft:geometry'][0]
host_bones=base_geom['bones']
anchors={'rightItem':{'pivot':[7.55,11.25,-2.72],'parent':'bastion_right_gauntlet'},'leftItem':{'pivot':[-7.55,11.25,-2.72],'parent':'bastion_left_gauntlet'}}
byname={b['name']:b for b in host_bones}
for anchor,info in anchors.items():
 b=byname[anchor]; assert b.get('pivot')==info['pivot'] and b.get('parent')==info['parent']

def rebase_equipment(filename,mesh_bone_name,anchor_name):
 p=RP/'models/entity/dread_bastion'/filename; d=load(p); geom=d['minecraft:geometry'][0]
 original=geom['bones']; assert len(original)==1 and original[0].get('cubes')
 source_root=original[0]; anchor=anchors[anchor_name]['pivot']
 mesh={k:copy.deepcopy(v) for k,v in source_root.items() if k not in ('name','parent','pivot','cubes')}
 mesh.update({'name':mesh_bone_name,'parent':anchor_name,'pivot':list(anchor)})
 cubes=[]
 for cube in source_root['cubes']:
  c=copy.deepcopy(cube); c['origin']=[round(c['origin'][i]+anchor[i],8) for i in range(3)]
  if 'pivot' in c:c['pivot']=[round(c['pivot'][i]+anchor[i],8) for i in range(3)]
  cubes.append(c)
 mesh['cubes']=cubes
 copied=[]
 for hb in host_bones:
  cb=copy.deepcopy(hb); cb.pop('cubes',None); copied.append(cb)
 geom['bones']=[mesh]+copied
 for key in ('visible_bounds_width','visible_bounds_height','visible_bounds_offset'):
  if key in base_geom['description']:geom['description'][key]=copy.deepcopy(base_geom['description'][key])
 dump(p,d)
 return len(cubes),len(copied)

maul=rebase_equipment('dread_bastion_maul.geo.json','bastion_maul_mesh','rightItem')
shield=rebase_equipment('dread_bastion_bulwark_shield.geo.json','bastion_bulwark_shield_mesh','leftItem')

for name in ['bastion_model_orb.particle.json','bastion_ward_veil.particle.json','bastion_shield_pulse.particle.json']:
 p=RP/'particles'/name; d=load(p); tint=d['particle_effect']['components'].get('minecraft:particle_appearance_tinting')
 if tint and isinstance(tint.get('color'),dict) and 'interpolant' in tint['color']:tint['color']['interpolant']='variable.particle_age/variable.particle_lifetime'
 billboard=d['particle_effect']['components'].get('minecraft:particle_appearance_billboard',{})
 if name=='bastion_ward_veil.particle.json':billboard['size']=['0.022 + variable.particle_random_1*0.014']*2
 dump(p,d)

for root in (BP,RP):
 p=root/'manifest.json'; d=load(p); d['header']['version']=[1,0,3]
 for mod in d['modules']:mod['version']=[1,0,3]
 if root==BP:
  for dep in d.get('dependencies',[]):
   if dep['uuid']=='62f9217b-3e8a-42d4-8af5-7ee5d680ad74':dep['version']=[1,0,3]
 dump(p,d)
print({'maul_cubes':maul[0],'shield_cubes':shield[0],'copied_host_bones_each':29})
