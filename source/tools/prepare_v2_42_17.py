#!/usr/bin/env python3
"""Prepare v2.42.17 entity and model data before tests and packaging."""
from __future__ import annotations
import argparse, json
from pathlib import Path

GROUND_COMPONENT="minecraft:movement.basic"
JUMP_COMPONENT="minecraft:jump.static"
ARCHER_BONES=("oathbow_stave","bowstring","drawn_arrow")
BUILDER_EDITS=(
 ("self.bone('oathbow_stave',(-12,27,-8),'root')","self.bone('oathbow_stave',(-12,27,-8),'arm_bow')"),
 ("self.bone('bowstring',(-12,27,-7),'root')","self.bone('bowstring',(-12,27,-7),'arm_bow')"),
 ("self.bone('drawn_arrow',(-7,31,-12),'root')","self.bone('drawn_arrow',(-7,31,-12),'arm_bow')"),
)

def apply(root:Path)->dict:
 bp=root/'src'/'BP'; rp=root/'src'/'RP'
 if not bp.is_dir() or not rp.is_dir():
  raise RuntimeError(f"Expected src/BP and src/RP under {root}")
 grounded=[]
 for path in sorted((bp/'entities').glob('*.json')):
  data=json.loads(path.read_text(encoding='utf-8'))
  components=data.get('minecraft:entity',{}).get('components',{})
  if GROUND_COMPONENT not in components:
   continue
  components[JUMP_COMPONENT]={"jump_power":0.42}
  path.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
  grounded.append(path.stem)
 if len(grounded)!=17:
  raise RuntimeError(f"Expected 17 ground-moving entities, found {len(grounded)}: {grounded}")
 models=[]
 for filename in ('bone_archer.geo.json','bone_archer_evolution.geo.json'):
  path=rp/'models'/'entity'/filename
  data=json.loads(path.read_text(encoding='utf-8'))
  fixed=0
  for form in data.get('minecraft:geometry',[]):
   bones=form.get('bones',[]); names={bone.get('name') for bone in bones}
   if 'arm_bow' not in names:
    continue
   for bone in bones:
    if bone.get('name') in ARCHER_BONES:
     bone['parent']='arm_bow'; fixed+=1
  if not fixed:
   raise RuntimeError(f"No Bone Archer bow rig attachments found in {filename}")
  path.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
  models.append(filename)
 builder=root/'tools'/'build_bone_archer_revenant_line.py'
 source=builder.read_text(encoding='utf-8')
 for old,new in BUILDER_EDITS:
  if old in source: source=source.replace(old,new)
  elif new not in source: raise RuntimeError(f"Bone Archer generator missing expected rig statement: {old}")
 builder.write_text(source,encoding='utf-8')
 return {"ground_entities":grounded,"archer_models":models}

if __name__=="__main__":
 parser=argparse.ArgumentParser();parser.add_argument('--root',type=Path,required=True);args=parser.parse_args()
 result=apply(args.root)
 print(f"Applied v2.42.17 locomotion/model preparation to {len(result['ground_entities'])} ground entities and {len(result['archer_models'])} Bone Archer geometry files.")
