from pathlib import Path
import argparse, zipfile, json
ROOT=Path(__file__).resolve().parent.parent
parser=argparse.ArgumentParser(description='Package Gravebound BP/RP folders into Bedrock MCPACK and MCADDON files')
parser.add_argument('--bp-dir',type=Path,default=ROOT/'Behavior_Pack')
parser.add_argument('--rp-dir',type=Path,default=ROOT/'Resource_Pack')
parser.add_argument('--output-dir',type=Path,default=ROOT/'release')
a=parser.parse_args(); out=a.output_dir.resolve(); out.mkdir(parents=True,exist_ok=True)
def zip_dir(folder,target):
 with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
  for p in sorted(folder.rglob('*')):
   if p.is_file():z.write(p,p.relative_to(folder).as_posix())
bp=out/'Gravebound_Bone_Guard_Progression_BP_Pass_05.mcpack'
rp=out/'Dread_Bastion_R12_Presentation_Pass_05_RP.mcpack'
mc=out/'Dread_Bastion_R12_Presentation_Pass_05.mcaddon'
zip_dir(a.bp_dir,bp);zip_dir(a.rp_dir,rp)
with zipfile.ZipFile(mc,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:z.write(bp,bp.name);z.write(rp,rp.name)
for p in [bp,rp,mc]:
 with zipfile.ZipFile(p) as z:
  assert z.testzip() is None
  for n in z.namelist():
   if n.endswith('.json'):json.loads(z.read(n))
print('Packaged and statically parsed:',bp,rp,mc)
