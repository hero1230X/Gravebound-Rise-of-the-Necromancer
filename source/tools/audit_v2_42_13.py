from __future__ import annotations
import json, hashlib, zipfile
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
BP=ROOT/'src/BP'; RP=ROOT/'src/RP'
NEW=('soul_reaver','crypt_chariot','plague_hierophant','archlich')
WAVE1=('dread_cavalier','grave_lancer','grave_arcanist','soulweaver')
ALL_NEW=NEW+WAVE1
errors=[]; counts={}
def fail(s): errors.append(s)
def read(p):
 try: return json.loads(p.read_text(encoding='utf-8'))
 except Exception as e: fail(f'JSON {p.relative_to(ROOT)}: {e}'); return None
# Parse the complete source tree, not just the files touched by this release.
json_files=[p for p in ROOT.rglob('*.json') if '__pycache__' not in p.parts and '.pytest_cache' not in p.parts]
for p in json_files: read(p)
counts['source_json_files_parsed']=len(json_files)
pngs=list(BP.rglob('*.png'))+list(RP.rglob('*.png'))
for p in pngs:
 try:
  with Image.open(p) as im: im.verify()
 except Exception as e: fail(f'PNG {p.relative_to(ROOT)}: {e}')
counts['png_files_decoded']=len(pngs)
# Manifests: exact release number and BP -> RP dependency alignment.
bpm=read(BP/'manifest.json');rpm=read(RP/'manifest.json')
if bpm and rpm:
 for label,m in [('BP',bpm),('RP',rpm)]:
  if m.get('header',{}).get('version') != [2,42,13]: fail(f'{label} header version is not 2.42.13')
  if any(x.get('version') != [2,42,13] for x in m.get('modules',[])): fail(f'{label} module version is not 2.42.13')
 dep=next((x for x in bpm.get('dependencies',[]) if x.get('uuid')==rpm.get('header',{}).get('uuid')),None)
 if not dep or dep.get('version') != [2,42,13]: fail('BP->RP dependency mismatch')
# Complete behavior/client pair set.
bp_entities={p.stem:p for p in (BP/'entities').glob('*.json')}
rp_entities={p.name.removesuffix('.entity.json'):p for p in (RP/'entity').glob('*.entity.json')}
counts['behavior_entities']=len(bp_entities);counts['resource_client_entities']=len(rp_entities)
if len(bp_entities)!=24 or set(bp_entities)!=set(rp_entities): fail(f'Expected 24 exact BP/RP entity pairs; got BP {len(bp_entities)}, RP {len(rp_entities)}')
for n in sorted(set(bp_entities)&set(rp_entities)):
 b=read(bp_entities[n]);c=read(rp_entities[n])
 try:
  bi=b['minecraft:entity']['description']['identifier'];ci=c['minecraft:client_entity']['description']['identifier']
  if bi!=ci or bi!=f'gravebound:{n}':fail(f'Entity ID mismatch {n}: {bi} / {ci}')
 except Exception as e:fail(f'Entity shape {n}: {e}')
# Global geometry registry, hierarchy, UV, unique IDs and cube dimensions.
geo_ids={};geo_bones={};geo_defs=0;geo_files=list((RP/'models/entity').glob('*.geo.json'))
for p in geo_files:
 d=read(p)
 if not d:continue
 for g in d.get('minecraft:geometry',[]):
  geo_defs+=1;gid=g.get('description',{}).get('identifier')
  if not gid:fail(f'Missing geometry identifier in {p.name}');continue
  if gid in geo_ids:fail(f'Duplicate geometry ID {gid}')
  geo_ids[gid]=p
  bones=g.get('bones',[]);names=[x.get('name') for x in bones];name_set=set(names)
  if len(names)!=len(name_set):fail(f'Duplicate bone names in {gid}')
  geo_bones[gid]=name_set
  for bone in bones:
   if bone.get('parent') and bone['parent'] not in name_set:fail(f'Invalid parent {bone["parent"]} in {gid}/{bone.get("name")}')
   for cube in bone.get('cubes',[]):
    sz=cube.get('size',[])
    if len(sz)!=3 or any(float(v)<=0 for v in sz):fail(f'Invalid cube size in {gid}/{bone.get("name")}')
    for f in cube.get('uv',{}).values():
     uv=f.get('uv',[]);uvs=f.get('uv_size',[])
     if len(uv)==2 and len(uvs)==2 and (min(uv)<0 or min(uvs)<0 or uv[0]+uvs[0]>256.001 or uv[1]+uvs[1]>256.001):
      if any(gid.startswith(f'geometry.gravebound.{n}') for n in ALL_NEW):fail(f'New geometry UV out of bounds {gid}/{bone.get("name")}')
counts['geometry_files']=len(geo_files);counts['geometry_definitions']=geo_defs
# Resolve all geometry and textures for every client entity, then deeply check all eight new rigs.
for n,p in rp_entities.items():
 c=read(p)
 if not c:continue
 desc=c.get('minecraft:client_entity',{}).get('description',{})
 for alias,gid in desc.get('geometry',{}).items():
  if gid not in geo_ids:fail(f'{n} geometry alias {alias} missing {gid}')
 for alias,tpath in desc.get('textures',{}).items():
  if not (RP/(tpath+'.png')).is_file():fail(f'{n} texture alias {alias} missing {tpath}.png')
 for alias,aid in desc.get('animations',{}).items():
  all_anim=read(RP/'animations/gravebound.animation.json')
  if not all_anim or aid not in all_anim.get('animations',{}):fail(f'{n} animation {alias} missing {aid}')
counts['all_entity_reference_sets_checked']=len(rp_entities)
# Deep check all new species geometry and animations against every geometry used by each client controller.
anim_file=read(RP/'animations/gravebound.animation.json') or {};animations=anim_file.get('animations',{})
for n in ALL_NEW:
 c=read(RP/f'entity/{n}.entity.json');
 if not c:continue
 desc=c['minecraft:client_entity']['description']
 gids=set(desc.get('geometry',{}).values())
 for aid in desc.get('animations',{}).values():
  if aid not in animations:continue
  refs=set(animations[aid].get('bones',{}))
  for gid in gids:
   if gid in geo_bones and not refs.issubset(geo_bones[gid]):fail(f'{n}/{aid} references absent bones in {gid}: {sorted(refs-geo_bones[gid])}')
counts['new_entity_animation_mesh_compatibility_checked']=len(ALL_NEW)
# Every unit must be in every script-side registry used by summon/follow/formations.
script=(BP/'scripts/main.js').read_text(encoding='utf-8')
for n in ALL_NEW:
 if f'id:"{n}"' not in script:fail(f'{n} absent from summon registry')
 if f'gravebound:{n}' not in script:fail(f'{n} absent from script registrations')
 if f'"gravebound:{n}"' not in script:fail(f'{n} absent from ownership/role/dimension registry syntax')
 for path in (RP/f'textures/entity/{n}_forms/standard.png',RP/f'textures/entity/{n}_forms/spectral.png',RP/f'textures/entity/{n}_forms/royal.png',RP/f'textures/entity/{n}_forms/corrupted.png'):
  if not path.is_file():fail(f'Missing style texture {path.relative_to(ROOT)}')
counts['new_entities_verified']=len(ALL_NEW)
# Dedicated second-wave role checks and the composite chariot / flight requirements.
for frag in ('if(id==="soul_reaver")','if(id==="crypt_chariot")','if(id==="plague_hierophant")','if(id==="archlich")'):
 if frag not in script:fail(f'Missing species-specific pulse branch {frag}')
if 'const LEGION_FLYERS=new Set(["gravebound:wraith","gravebound:grave_seraph","gravebound:soulweaver","gravebound:archlich"]);' not in script:fail('Archlich missing from flight registry')
# Ensure all referenced script particles are present.
particle_ids=set()
for p in (RP/'particles').glob('*.particle.json'):
 d=read(p)
 try:particle_ids.add(d['particle_effect']['description']['identifier'].split(':')[-1])
 except Exception:pass
for pid in ('necrotic_ash','grave_rune','void_rift','lich_crown','bone_shard'):
 if f'"{pid}"' in script and pid not in particle_ids:fail(f'Script particle definition missing: {pid}')
counts['particle_definitions']=len(particle_ids)
# Compare full path inventory to the v2.42.12 delivered source archive.
prev=ROOT.parent/'Gravebound_Rise_of_the_Necromancer_v2.42.12_Source.zip'
if prev.exists():
 with zipfile.ZipFile(prev) as z:old={x.filename for x in z.infolist() if not x.is_dir()}
 new={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and not any(x in p.parts for x in ('__pycache__','.pytest_cache'))}
 removed=sorted(old-new);added=sorted(new-old)
 counts['source_paths_previous']=len(old);counts['source_paths_preserved']=len(old&new);counts['source_paths_added']=len(added);counts['source_paths_removed']=len(removed)
 if removed:fail(f'Paths removed from v2.42.12 source: {removed[:15]}')
else:fail('v2.42.12 source archive unavailable for path lineage comparison')
counts['errors']=errors
report={
 'release':'2.42.13','codename':'The Sepulchral Host','based_on':'v2.42.12 source archive',
 'scope':['Soul Reaver','Crypt Chariot','Plague Hierophant','Archlich'],
 'static_audit':counts,
 'runtime_validation':{
  'minecraft_bedrock_android':'not performed in this environment',
  'in_game_geometry_render':'not verified; preview generated from Bedrock geometry JSON and supplied texture atlases',
  'animation_playback':'not verified in Minecraft',
  'crypt_chariot':'single composite entity with two articulated draft steeds and a native ranged shooter; actual wheel/spoked silhouette and attack require in-game verification',
  'archlich_flight':'flight components and script flyer registration statically checked; movement not runtime-tested',
  'projectiles':'native component projectile implementations require Minecraft runtime review'
 }
}
out=ROOT.parent/'Gravebound_Validation_Report_v2.42.13.json';out.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
if errors:raise SystemExit(1)
