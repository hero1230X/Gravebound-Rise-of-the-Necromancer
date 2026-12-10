#!/usr/bin/env python3
"""Apply the retained locomotion jump fix; model generation is intentionally excluded."""
from __future__ import annotations
import argparse, json
from pathlib import Path

GROUND_COMPONENT="minecraft:movement.basic"
JUMP_COMPONENT="minecraft:jump.static"

def apply(root:Path)->dict:
    bp=root/'src'/'BP'
    if not bp.is_dir():
        raise RuntimeError(f"Expected src/BP under {root}")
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
    return {"ground_entities":grounded,"model_generation":"disabled"}

if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument('--root',type=Path,required=True);args=parser.parse_args()
    result=apply(args.root)
    print(f"Applied locomotion preparation to {len(result['ground_entities'])} ground entities; no geometry or bones generated.")
