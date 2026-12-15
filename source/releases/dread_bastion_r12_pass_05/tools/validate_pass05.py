from pathlib import Path
import argparse,json,zipfile,hashlib,copy,re,io,sys
ROOT=Path(__file__).resolve().parent.parent.parent
parser=argparse.ArgumentParser(description='Static validation for Dread Bastion R12 Pass 05')
parser.add_argument('--bp-dir',type=Path,default=ROOT/'Behavior_Pack')
parser.add_argument('--rp-dir',type=Path,default=ROOT/'Resource_Pack')
parser.add_argument('--pass04-mcaddon',type=Path,default=ROOT/'INPUTS/Dread_Bastion_R12_Presentation_Pass_04.mcaddon')
parser.add_argument('--baseline-source-zip',type=Path,default=ROOT/'INPUTS/Gravebound_Bone_Guard_Full_Progression_01_Source_v1.1.zip')
args=parser.parse_args(); BP=args.bp_dir.resolve(); RP=args.rp_dir.resolve()
errors=[]; checks=[]
def ok(label,cond,detail=''):
 checks.append((label,bool(cond),detail))
 if not cond:errors.append((label,detail))
def j(p):return json.loads(Path(p).read_text())

json_files=list(BP.rglob('*.json'))+list(RP.rglob('*.json'))
for p in json_files:
 try:j(p)
 except Exception as e:errors.append((f'JSON parse {p}',str(e)))
ok('All pack JSON parses',not errors,f'{len(json_files)} JSON files')

with zipfile.ZipFile(args.baseline_source_zip) as src,zipfile.ZipFile(args.pass04_mcaddon) as outer:
 rp_name=next(n for n in outer.namelist() if n.endswith('_Pass_04_RP.mcpack'))
 orig=zipfile.ZipFile(io.BytesIO(outer.read(rp_name)))
 baseline=json.loads(src.read('Resource_Pack/models/entity/dread_bastion/dread_bastion_base.geo.json'))['minecraft:geometry'][0]
 r12=json.loads(orig.read('models/entity/dread_bastion/dread_bastion_base.geo.json'))['minecraft:geometry'][0]
 stripped=copy.deepcopy(r12)
 for b in stripped['bones']:b.pop('locators',None)
 ok('R12 body equals approved source after removing locators',stripped==baseline)
 ok('R12 body rig count',len(r12['bones'])==29 and sum(len(b.get('cubes',[])) for b in r12['bones'])==401)
 ok('Approved Bastion atlas byte-identical',src.read('Resource_Pack/textures/entity/dread_bastion_base.png')==(RP/'textures/entity/dread_bastion_base.png').read_bytes())
 ok('Equipment atlas byte-identical',src.read('Resource_Pack/textures/entity/dread_bastion_equipment/dread_bastion_equipment.png')==(RP/'textures/entity/dread_bastion_equipment/dread_bastion_equipment.png').read_bytes())
 for f in ['dread_bastion_maul.geo.json','dread_bastion_bulwark_shield.geo.json']:
  ok(f'{f} original mesh matches baseline',src.read('Resource_Pack/models/entity/dread_bastion/'+f)==orig.read('models/entity/dread_bastion/'+f))

host=j(RP/'models/entity/dread_bastion/dread_bastion_base.geo.json')['minecraft:geometry'][0]
hostbones=host['bones']; hostmap={b['name']:b for b in hostbones}
expected={'rightItem':([7.55,11.25,-2.72],'bastion_right_gauntlet'),'leftItem':([-7.55,11.25,-2.72],'bastion_left_gauntlet')}
for name,(pivot,parent) in expected.items():
 b=hostmap.get(name,{})
 ok(f'{name} exact approved anchor',b.get('pivot')==pivot and b.get('parent')==parent)

with zipfile.ZipFile(args.pass04_mcaddon) as outer:
 rp_name=next(n for n in outer.namelist() if n.endswith('_Pass_04_RP.mcpack'))
 orig=zipfile.ZipFile(io.BytesIO(outer.read(rp_name)))
 for f,meshname,anchorname in [('dread_bastion_maul.geo.json','bastion_maul_mesh','rightItem'),('dread_bastion_bulwark_shield.geo.json','bastion_bulwark_shield_mesh','leftItem')]:
  new=j(RP/'models/entity/dread_bastion'/f)['minecraft:geometry'][0]
  old=json.loads(orig.read('models/entity/dread_bastion/'+f))['minecraft:geometry'][0]
  mesh=new['bones'][0]; anchor=expected[anchorname][0]
  ok(f'{f} mesh-first correct parent',mesh['name']==meshname and mesh.get('parent')==anchorname)
  ok(f'{f} mesh pivot equals anchor',mesh.get('pivot')==anchor)
  inverse=[]
  for c in mesh['cubes']:
   q=copy.deepcopy(c);q['origin']=[round(q['origin'][i]-anchor[i],8) for i in range(3)]
   if 'pivot' in q:q['pivot']=[round(q['pivot'][i]-anchor[i],8) for i in range(3)]
   inverse.append(q)
  ok(f'{f} mesh cube data preserved under inverse translation',inverse==old['bones'][0]['cubes'])
  skeleton=copy.deepcopy(hostbones)
  for b in skeleton:b.pop('cubes',None)
  ok(f'{f} copied exact 29-bone skeleton',new['bones'][1:]==skeleton)
  allbones={b['name']:b for b in new['bones']}
  ok(f'{f} parent refs resolve',all(b.get('parent') is None or b['parent'] in allbones for b in new['bones']))
  cyc=False
  for n in allbones:
   seen=set();cur=n
   while cur in allbones and allbones[cur].get('parent'):
    if cur in seen:cyc=True;break
    seen.add(cur);cur=allbones[cur]['parent']
   if cyc:break
  ok(f'{f} hierarchy acyclic',not cyc)

geo_ids={}
for p in RP.rglob('*.geo.json'):
 for g in j(p)['minecraft:geometry']:geo_ids.setdefault(g['description']['identifier'],[]).append(p)
ok('Geometry IDs unique',all(len(v)==1 for v in geo_ids.values()))
for p in (RP/'attachables').glob('*.json'):
 d=j(p)['minecraft:attachable']['description']
 if 'controller.render.item_default' in d.get('render_controllers',[]):
  ok(p.name+' enchanted aliases','enchanted' in d.get('materials',{}) and 'enchanted' in d.get('textures',{}))
  for g in d.get('geometry',{}).values():ok(p.name+' geometry resolves',g in geo_ids)
  for t in d.get('textures',{}).values():ok(p.name+' texture resolves',(RP/(t+'.png')).exists())

for name in ['bone_guard_advanced_sword.json','bone_guard_standard_sword.json','bone_guard_advanced_shield.json','bone_guard_standard_shield.json','bone_guard_elite_sword.json','bone_guard_elite_shield.json']:
 d=j(RP/'attachables'/name)['minecraft:attachable']['description']
 ok(name+' default/enchanted parity',d['materials']['enchanted']==d['materials']['default'] and d['textures']['enchanted']==d['textures']['default'])

for name,slot in [('dread_bastion_maul','slot.weapon.mainhand'),('dread_bastion_bulwark_shield','slot.weapon.offhand')]:
 item=j(BP/'items'/f'{name}.json')['minecraft:item']; a=j(RP/'attachables'/f'{name}.attachable.json')['minecraft:attachable']['description']
 ok(name+' item/attachable ID',item['description']['identifier']==a['identifier'])
 ok(name+' wearable slot',item['components']['minecraft:wearable']['slot']==slot)
 ok(name+' geometry ref',a['geometry']['default'] in geo_ids)
loot=j(BP/'loot_tables/entities/dread_bastion_preview_equipment.json')
items=[e['name'] for pool in loot['pools'] for e in pool['entries']]
ok('Bastion loot equips maul and shield',set(items)=={'gravebound:dread_bastion_maul','gravebound:dread_bastion_bulwark_shield'})

components=j(BP/'entities/dread_bastion_base_preview.json')['minecraft:entity']['components']
ok('Full knockback resistance removed','minecraft:knockback_resistance' not in components)
ok('Physics retained',components.get('minecraft:physics')=={'has_collision':True,'has_gravity':True})
ok('Health/collision/persistence retained',components.get('minecraft:health',{}).get('value')==300 and components.get('minecraft:collision_box',{}).get('width')==2 and 'minecraft:persistent' in components)

particles='\n'.join(p.read_text() for p in (RP/'particles').glob('*.json'))
ok('Malformed historical particle tokens absent',not re.search(r'variable\\.particle(age|lifetime|random1)',particles,re.I))
ok('Documented particle identifiers present','variable.particle_age/variable.particle_lifetime' in particles and 'variable.particle_random_1' in particles)

bp=j(BP/'manifest.json');rp=j(RP/'manifest.json')
ok('BP/RP versions synchronized',bp['header']['version']==rp['header']['version']==[1,0,3])
ok('BP dependency exact',bp['dependencies'][0]['uuid']==rp['header']['uuid'] and bp['dependencies'][0]['version']==rp['header']['version'])
ok('RP no reverse dependency','dependencies' not in rp)

for label,passed,detail in checks:print(('PASS' if passed else 'FAIL')+' | '+label+((' | '+detail) if detail else ''))
print(f'CHECKS={len(checks)} FAILURES={len(errors)}')
if errors:
 for e in errors:print('ERROR',e)
 sys.exit(1)
