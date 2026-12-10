import json, hashlib, zipfile
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
BP=ROOT/'src/BP'; RP=ROOT/'src/RP'
NEW=('dread_cavalier','grave_lancer','grave_arcanist','soulweaver')
errors=[]; counts={}
def fail(msg): errors.append(msg)
def parse(p):
 try: return json.loads(p.read_text(encoding='utf-8'))
 except Exception as e: fail(f'JSON: {p.relative_to(ROOT)}: {e}'); return None
# Parse all source JSON and decode all pack PNG files.
json_files=list(ROOT.rglob('*.json'))
for p in json_files: parse(p)
counts['source_json_files_parsed']=len(json_files)
pngs=list(BP.rglob('*.png'))+list(RP.rglob('*.png'))
for p in pngs:
 try:
  with Image.open(p) as im: im.verify()
 except Exception as e: fail(f'PNG: {p.relative_to(ROOT)}: {e}')
counts['resource_pngs_decoded']=len(pngs)
# Manifests and pack dependency alignment.
bpm=parse(BP/'manifest.json'); rpm=parse(RP/'manifest.json')
if bpm and rpm:
 for label,m in [('BP',bpm),('RP',rpm)]:
  if m.get('header',{}).get('version') != [2,42,12]: fail(f'{label} header version mismatch')
  if any(x.get('version') != [2,42,12] for x in m.get('modules',[])): fail(f'{label} module version mismatch')
 r_uuid=rpm.get('header',{}).get('uuid'); dep=next((x for x in bpm.get('dependencies',[]) if x.get('uuid')==r_uuid),None)
 if not dep or dep.get('version') != [2,42,12]: fail('BP -> RP dependency mismatch')
# Entity pair validation.
bp_entities={p.stem:p for p in (BP/'entities').glob('*.json')}
rp_entities={p.name.removesuffix('.entity.json'):p for p in (RP/'entity').glob('*.entity.json')}
counts['behavior_entities']=len(bp_entities); counts['resource_client_entities']=len(rp_entities)
if set(bp_entities)!=set(rp_entities): fail(f'BP/RP entity filename mismatch: BP-only {sorted(set(bp_entities)-set(rp_entities))}, RP-only {sorted(set(rp_entities)-set(bp_entities))}')
for n in sorted(set(bp_entities)&set(rp_entities)):
 b=parse(bp_entities[n]); c=parse(rp_entities[n])
 try:
  bi=b['minecraft:entity']['description']['identifier']; ci=c['minecraft:client_entity']['description']['identifier']
  if bi!=ci: fail(f'Entity ID mismatch for {n}: {bi} vs {ci}')
 except Exception as e: fail(f'Entity structure {n}: {e}')
# Collect all geometry definitions and validate skeleton hierarchy and UV coordinates.
geo_ids={}; geo_bones={}; geo_files=list((RP/'models/entity').glob('*.geo.json'))
for p in geo_files:
 d=parse(p)
 if not d: continue
 for g in d.get('minecraft:geometry',[]):
  desc=g.get('description',{}); gid=desc.get('identifier')
  if not gid: fail(f'No geometry identifier in {p.name}'); continue
  if gid in geo_ids: fail(f'Duplicate geometry ID {gid}')
  geo_ids[gid]=p
  bones=g.get('bones',[]); names=[x.get('name') for x in bones]
  if len(names)!=len(set(names)): fail(f'Duplicate bone names in {gid}')
  bone_set=set(names); geo_bones[gid]=bone_set
  for bone in bones:
   parent=bone.get('parent')
   if parent and parent not in bone_set: fail(f'Invalid parent {parent} in {gid}')
   for cube in bone.get('cubes',[]):
    size=cube.get('size',[])
    if len(size)!=3 or any(float(x)<=0 for x in size): fail(f'Invalid cube size in {gid}/{bone.get("name")}')
    for face in cube.get('uv',{}).values():
     uv=face.get('uv',[]); uvs=face.get('uv_size',[])
     if gid.startswith(tuple(f'geometry.gravebound.{n}' for n in NEW)) and len(uv)==2 and len(uvs)==2 and (min(uv)<0 or min(uvs)<0 or uv[0]+uvs[0]>256.001 or uv[1]+uvs[1]>256.001): fail(f'UV out of bounds in new geometry {gid}/{bone.get("name")}')
counts['geometry_files']=len(geo_files);counts['geometry_definitions']=len(geo_ids)
# Animation file references and per-new-unit bone coverage.
anim=parse(RP/'animations/gravebound.animation.json') or {}
animations=anim.get('animations',{})
counts['animation_ids']=len(animations)
for n in NEW:
 c=parse(RP/f'entity/{n}.entity.json')
 if not c: continue
 d=c['minecraft:client_entity']['description']
 for alias,gid in d.get('geometry',{}).items():
  if gid not in geo_ids: fail(f'{n}: geometry alias {alias} does not resolve: {gid}')
 for alias,path in d.get('textures',{}).items():
  if not (RP/(path+'.png')).is_file(): fail(f'{n}: texture alias {alias} missing file {path}.png')
 for alias,aid in d.get('animations',{}).items():
  if aid not in animations: fail(f'{n}: animation alias {alias} missing {aid}')
  else:
   refs=set(animations[aid].get('bones',{}))
   for gid in set(d.get('geometry',{}).values()):
    if gid in geo_bones and not refs.issubset(geo_bones[gid]): fail(f'{n}: {aid} references bones absent from {gid}: {sorted(refs-geo_bones[gid])}')
 b=parse(BP/f'entities/{n}.json')['minecraft:entity']
 if b['description']['identifier']!=f'gravebound:{n}': fail(f'{n}: unexpected entity identifier')
counts['new_entities_verified']=len(NEW)
# Particle IDs explicitly used by the new pulse path.
particle_files=list((RP/'particles').glob('*.particle.json'))
particle_ids=set()
for p in particle_files:
 d=parse(p)
 try: particle_ids.add(d['particle_effect']['description']['identifier'])
 except Exception: pass
script=(BP/'scripts/main.js').read_text()
for pid in ('wraith_flame','soul_lance','soul_arc','grave_rune','lich_crown','soul_mote','void_rift'):
 if f'"{pid}"' not in script: fail(f'New ability script missing expected particle reference {pid}')
 if not any(pid in p.name for p in particle_files): fail(f'Particle definition missing: {pid}')
counts['particle_definitions']=len(particle_files)
# Ensure the new units are listed in summon registry and ownership/flyer sets.
for n in NEW:
 if f'id:"{n}"' not in script: fail(f'{n} missing from summon registry')
 if f'gravebound:{n}' not in script: fail(f'{n} missing from script entity registration')
# Source archive tree comparison against the last recovered source snapshot.
previous=Path('/mnt/data/gravebound_latest/Gravebound_Rise_of_the_Necromancer_v2.42.9_Source.zip')
preserved=None; removed=[]; added=[]
if previous.exists():
 with zipfile.ZipFile(previous) as z:
  old={i.filename for i in z.infolist() if not i.is_dir()}
 newpaths={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and not any(x in p.parts for x in ('__pycache__','.pytest_cache'))}
 preserved=len(old & newpaths); removed=sorted(old-newpaths); added=sorted(newpaths-old)
 if removed: fail(f'Source paths removed from recovered baseline: {removed[:15]}')
 counts['source_paths_preserved']=preserved; counts['source_paths_added']=len(added); counts['source_paths_removed']=len(removed)
counts['errors']=errors
report={'release':'2.42.12','based_on':'2.42.10 working tree, compared against recovered v2.42.9 source archive','scope':'Four new Warbound Court units; existing entities retained','static_audit':counts,'runtime_validation':{'minecraft_bedrock_android':'not performed in this environment','in_game_geometry_render':'not verified; preview generated from source geometry JSON','animation_playback':'not verified in Minecraft','cavalry_mounting':'composite single-entity rider-and-warhorse rig; no separate vanilla mount entity','ranged_projectile':'Grave Arcanist uses vanilla minecraft:shulker_bullet for reliable native shooter compatibility; projectile appearance requires in-game review'},'second_wave_reserved':['Soul Reaver','Crypt Chariot','Plague Hierophant','Archlich']}
out=ROOT.parent/'Gravebound_Validation_Report_v2.42.12.json';out.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
if errors: raise SystemExit(1)
