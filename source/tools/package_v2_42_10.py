from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED, ZIP_STORED
import hashlib, json, io, subprocess, sys
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
WORK=ROOT.parent
BP=ROOT/'src'/'BP'; RP=ROOT/'src'/'RP'
OUT=WORK.parent
VERSION='2.42.10'
VERSION_TUPLE=[2,42,10]

# Run independent audits/tests before packaging.
commands=[
    ([sys.executable,str(Path(__file__).with_name('audit_v2_42_10.py'))], 'geometry/reference audit'),
    ([sys.executable,'-m','pytest','-q'], 'pytest suite'),
    (['node','--check',str(BP/'scripts/main.js')], 'JavaScript syntax'),
    (['node',str(ROOT/'tests/test_ai_targeting.js')], 'AI targeting simulation'),
    (['node',str(ROOT/'tests/test_squad_coordination.js')], 'squad coordination simulation'),
]
results={}
for cmd,label in commands:
    proc=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True)
    results[label]={'exit_code':proc.returncode,'stdout':proc.stdout.strip(),'stderr':proc.stderr.strip()}
    if proc.returncode:
        print(f'FAILED: {label}\n{proc.stdout}\n{proc.stderr}')
        raise SystemExit(f'Pre-package validation failed: {label}')

# Count and validate every source JSON / resource PNG.
json_count=0
for p in ROOT.rglob('*.json'):
    if '.pytest_cache' in p.parts or '__pycache__' in p.parts: continue
    json.loads(p.read_text(encoding='utf-8')); json_count+=1
png_count=0; texture_bytes=0
for p in (RP/'textures').rglob('*.png'):
    with Image.open(p) as im: im.verify()
    png_count+=1; texture_bytes+=p.stat().st_size
zero=[str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file() and '.pytest_cache' not in p.parts and '__pycache__' not in p.parts and p.suffix!='.pyc' and p.stat().st_size==0]
if zero: raise SystemExit('Zero-byte source files: '+', '.join(zero))

# Source path preservation against the previous released source archive.
previous=WORK/f'Gravebound_Rise_of_the_Necromancer_v2.42.9_Source.zip'
with ZipFile(previous) as z:
    previous_paths={i.filename for i in z.infolist() if not i.is_dir()}
source_files=sorted(p for p in ROOT.rglob('*') if p.is_file() and '.pytest_cache' not in p.parts and '__pycache__' not in p.parts and p.suffix!='.pyc')
source_paths={p.relative_to(ROOT).as_posix() for p in source_files}
removed=sorted(previous_paths-source_paths); added=sorted(source_paths-previous_paths)
if removed: raise SystemExit('Source paths removed since v2.42.9: '+', '.join(removed))

# Manifests and BP dependency.
bm=json.loads((BP/'manifest.json').read_text()); rm=json.loads((RP/'manifest.json').read_text())
assert bm['header']['version']==rm['header']['version']==VERSION_TUPLE
assert bm['header']['uuid']!=rm['header']['uuid']
assert any(x.get('uuid')==rm['header']['uuid'] and x.get('version')==VERSION_TUPLE for x in bm.get('dependencies',[]))

# Build pack archives with manifests at their roots.
bp_out=WORK/f'Gravebound_Behavior_v{VERSION}.mcpack'
rp_out=WORK/f'Gravebound_Resources_v{VERSION}.mcpack'
for src,dst in ((BP,bp_out),(RP,rp_out)):
    with ZipFile(dst,'w',compression=ZIP_DEFLATED,compresslevel=9) as z:
        for p in sorted(x for x in src.rglob('*') if x.is_file()):
            z.write(p,p.relative_to(src).as_posix())
    with ZipFile(dst) as z:
        assert z.testzip() is None
        names={i.filename for i in z.infolist() if not i.is_dir()}
        expected={p.relative_to(src).as_posix() for p in src.rglob('*') if p.is_file()}
        assert names==expected,(dst.name,'path mismatch')
        for name in sorted(names): assert z.read(name)==(src/name).read_bytes(),(dst.name,name,'content mismatch')

addon=OUT/f'Gravebound_Rise_of_the_Necromancer_v{VERSION}.mcaddon'
with ZipFile(addon,'w',compression=ZIP_STORED) as z:
    z.write(bp_out,bp_out.name); z.write(rp_out,rp_out.name)
with ZipFile(addon) as outer:
    assert outer.testzip() is None
    assert set(outer.namelist())=={bp_out.name,rp_out.name}
    with ZipFile(io.BytesIO(outer.read(bp_out.name))) as b, ZipFile(io.BytesIO(outer.read(rp_out.name))) as r:
        assert b.testzip() is None and r.testzip() is None
        bman=json.loads(b.read('manifest.json')); rman=json.loads(r.read('manifest.json'))
        assert bman['header']['version']==rman['header']['version']==VERSION_TUPLE
        assert any(x.get('uuid')==rman['header']['uuid'] and x.get('version')==VERSION_TUPLE for x in bman['dependencies'])
        # Verify exact pilot geometry, controller and texture files inside the actual installable package.
        geo=json.loads(r.read('models/entity/bone_archer_evolution.geo.json'))['minecraft:geometry']
        assert len(geo)==7
        assert len({g['description']['identifier'] for g in geo})==7
        assert len([n for n in r.namelist() if n.startswith('textures/entity/bone_archer_forms/') and n.endswith('.png')])==5
        client=json.loads(r.read('entity/bone_archer.entity.json'))['minecraft:client_entity']['description']
        assert client['render_controllers']==['controller.render.gravebound_bone_archer_base','controller.render.gravebound_bone_archer_evolution']
        for name in r.namelist():
            if name.endswith('.json'): json.loads(r.read(name))
        for name in r.namelist():
            if name.startswith('textures/') and name.endswith('.png'):
                with Image.open(io.BytesIO(r.read(name))) as im: im.verify()

# Build a complete source archive, including the geometry preview and acceptance checklist.
source_zip=OUT/f'Gravebound_Rise_of_the_Necromancer_v{VERSION}_Source.zip'
with ZipFile(source_zip,'w',compression=ZIP_DEFLATED,compresslevel=9) as z:
    for p in source_files: z.write(p,p.relative_to(ROOT).as_posix())
with ZipFile(source_zip) as z:
    assert z.testzip() is None
    assert {i.filename for i in z.infolist() if not i.is_dir()}==source_paths

# Model counts for the Bone Archer pilot.
def cubes(g): return sum(len(b.get('cubes',[])) for b in g['bones'])
base_geo=json.loads((RP/'models/entity/bone_archer.geo.json').read_text())['minecraft:geometry'][0]
evo_geo=json.loads((RP/'models/entity/bone_archer_evolution.geo.json').read_text())['minecraft:geometry']
mesh_metrics={
 'standard_bones':len(base_geo['bones']), 'standard_cubes':cubes(base_geo),
 'evolved_forms':[{ 'identifier':g['description']['identifier'],'bones':len(g['bones']),'cubes':cubes(g)} for g in evo_geo],
 'distinct_evolution_geometry_signatures':len({json.dumps([(b['name'],b.get('parent'),b.get('cubes',[])) for b in g['bones'] if b.get('cubes')],sort_keys=True) for g in evo_geo}),
 'dedicated_texture_files':sorted(p.name for p in (RP/'textures/entity/bone_archer_forms').glob('*.png')),
 'dedicated_texture_dimensions':{p.name:list(Image.open(p).size) for p in sorted((RP/'textures/entity/bone_archer_forms').glob('*.png'))},
}

# Reports are deliberately explicit about the runtime boundary.
audit_report=json.loads((WORK/f'Gravebound_Validation_Report_v{VERSION}.json').read_text())
report={
 'release':VERSION,
 'scope':'Bone Archer visual redesign pilot only; other 15 undead unchanged',
 'source_preservation':{'previous_release':'2.42.9','previous_paths':len(previous_paths),'current_paths':len(source_paths),'removed_paths':removed,'added_paths':added,'path_preservation':'passed'},
 'static_geometry_audit':audit_report,
 'mesh_metrics':mesh_metrics,
 'tests':{
   'pytest':results['pytest suite']['stdout'].splitlines()[-1] if results['pytest suite']['stdout'] else 'passed',
   'node_syntax':'passed','AI_targeting':results['AI targeting simulation']['stdout'] or 'passed',
   'squad_coordination':results['squad coordination simulation']['stdout'] or 'passed',
 },
 'archive_audit':{
   'source_json_files_parsed':json_count,'resource_pngs_decoded':png_count,'resource_texture_bytes':texture_bytes,
   'zero_byte_files':0,'nested_mcpack_path_and_content_comparison':'passed',
   'outer_mcaddon_integrity':'passed','source_archive_integrity':'passed','package_reextraction_checks':'passed',
 },
 'runtime_validation':{
   'minecraft_bedrock_android':'not performed in this environment',
   'in_game_geometry_render':'not verified; provided preview is generated from geometry JSON, not the Bedrock renderer',
   'animation_playback':'not verified in Minecraft',
   'evolution_switching':'static event/render-controller path checked; not player-tested',
   'rank_and_doctrine_gameplay':'Behavior Pack unchanged; in-game regression not performed',
 },
 'artifacts':{}
}
report_path=OUT/f'Gravebound_Validation_Report_v{VERSION}.json'
report_path.write_text(json.dumps(report,indent=2)+'\n')
checksum_path=OUT/f'Gravebound_SHA256SUMS_v{VERSION}.txt'
for p in (addon,source_zip,report_path):
    if p != report_path:
        report['artifacts'][p.name]={'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
# A file cannot contain its own stable SHA-256; the checksum sidecar covers the report itself.
report_path.write_text(json.dumps(report,indent=2)+'\n')
lines=[f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}' for p in (addon,source_zip,report_path)]
checksum_path.write_text('\n'.join(lines)+'\n')

print(json.dumps({
 'addon':str(addon),'addon_bytes':addon.stat().st_size,
 'source':str(source_zip),'source_bytes':source_zip.stat().st_size,
 'report':str(report_path),'checksums':str(checksum_path),
 'source_paths_preserved':len(previous_paths),'source_paths_added':added,'source_paths_removed':removed,
 'json_count':json_count,'png_count':png_count,'mesh_metrics':mesh_metrics,
 'pytest':results['pytest suite']['stdout'].splitlines()[-1] if results['pytest suite']['stdout'] else 'passed',
 'errors':audit_report['errors'],'warnings':audit_report['warnings'],
},indent=2))
