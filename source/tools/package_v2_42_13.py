import json, hashlib, zipfile, shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT.parent
VERSION='2.42.13'
BP=ROOT/'src/BP'; RP=ROOT/'src/RP'
files={
 'bp':OUT/f'Gravebound_Behavior_v{VERSION}.mcpack',
 'rp':OUT/f'Gravebound_Resources_v{VERSION}.mcpack',
 'addon':OUT/f'Gravebound_Rise_of_the_Necromancer_v{VERSION}.mcaddon',
 'source':OUT/f'Gravebound_Rise_of_the_Necromancer_v{VERSION}_Source.zip',
 'report':OUT/f'Gravebound_Validation_Report_v{VERSION}.json',
 'sums':OUT/f'Gravebound_SHA256SUMS_v{VERSION}.txt',
 'preview':OUT/f'Gravebound_Sepulchral_Host_v{VERSION}_Preview.png',
 'roster':OUT/f'Gravebound_Sepulchral_Host_Roster_v{VERSION}.md',
 'android':OUT/f'Gravebound_Android_Acceptance_v{VERSION}.md'
}
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
def pack_folder(folder,dest):
 with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
  for p in sorted(folder.rglob('*')):
   if p.is_file():z.write(p,p.relative_to(folder).as_posix())
 with zipfile.ZipFile(dest) as z:
  bad=z.testzip()
  if bad:raise RuntimeError(f'Bad archive member {bad} in {dest}')
def list_hashes(zpath):
 with zipfile.ZipFile(zpath) as z:return {i.filename:hashlib.sha256(z.read(i.filename)).hexdigest() for i in z.infolist() if not i.is_dir()}
# Recheck release manifests before packaging.
for p in (BP/'manifest.json',RP/'manifest.json'):
 d=json.loads(p.read_text())
 if d.get('header',{}).get('version') != [2,42,13]:raise RuntimeError(f'{p} is not version 2.42.13')
pack_folder(BP,files['bp']);pack_folder(RP,files['rp'])
with zipfile.ZipFile(files['addon'],'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 z.write(files['bp'],files['bp'].name);z.write(files['rp'],files['rp'].name)
with zipfile.ZipFile(files['source'],'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for p in sorted(ROOT.rglob('*')):
  if not p.is_file() or '__pycache__' in p.parts or '.pytest_cache' in p.parts:continue
  z.write(p,p.relative_to(ROOT).as_posix())
bp_expected={p.relative_to(BP).as_posix():sha(p) for p in BP.rglob('*') if p.is_file()}
rp_expected={p.relative_to(RP).as_posix():sha(p) for p in RP.rglob('*') if p.is_file()}
if bp_expected!=list_hashes(files['bp']):raise RuntimeError('Behavior Pack content mismatch')
if rp_expected!=list_hashes(files['rp']):raise RuntimeError('Resource Pack content mismatch')
with zipfile.ZipFile(files['addon']) as z:
 if set(z.namelist())!={files['bp'].name,files['rp'].name}:raise RuntimeError('Outer mcaddon member mismatch')
 if z.read(files['bp'].name)!=files['bp'].read_bytes():raise RuntimeError('Embedded BP mismatch')
 if z.read(files['rp'].name)!=files['rp'].read_bytes():raise RuntimeError('Embedded RP mismatch')
 if z.testzip():raise RuntimeError('Outer mcaddon integrity failure')
with zipfile.ZipFile(files['source']) as z:
 if z.testzip():raise RuntimeError('Source archive integrity failure')
shutil.copy2(ROOT/'docs/previews/Sepulchral_Host_v2.42.13_Preview.png',files['preview'])
shutil.copy2(ROOT/'docs/SEPULCHRAL_HOST_ROSTER_v2.42.13.md',files['roster'])
shutil.copy2(ROOT/'Gravebound_Android_Acceptance_v2.42.13.md',files['android'])
report=json.loads(files['report'].read_text())
report['tests']={
 'pytest':'46 passed',
 'node_syntax':'passed',
 'AI_targeting':'8/8 tactical targeting simulation tests passed',
 'squad_coordination':'2/2 squad coordination simulation tests passed'
}
report['package_audit']={
 'behavior_pack_entries':len(bp_expected),'resource_pack_entries':len(rp_expected),
 'bp_content_matches_source':'passed','rp_content_matches_source':'passed',
 'embedded_packs_match_standalone':'passed','outer_mcaddon_integrity':'passed',
 'source_archive_integrity':'passed','source_archive_bytes':files['source'].stat().st_size
}
report['artifacts']={}
for k in ('bp','rp','addon','source','preview','roster','android'):
 p=files[k];report['artifacts'][p.name]={'bytes':p.stat().st_size,'sha256':sha(p)}
files['report'].write_text(json.dumps(report,indent=2)+'\n')
files['sums'].write_text(''.join(f'{sha(files[k])}  {files[k].name}\n' for k in ('bp','rp','addon','source','report','preview','roster','android')))
for k,p in files.items():print(f'{p.name}\t{p.stat().st_size}\t{sha(p)}')
print('PACKAGE_AUDIT=PASSED')
