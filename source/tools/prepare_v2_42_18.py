#!/usr/bin/env python3
"""Apply owner-only persistence to four undead that retain natural despawn rules."""
from __future__ import annotations
import argparse, json
from pathlib import Path

DESPAWNABLE=("ashen_revenant","crypt_stalker","soul_devourer","void_revenant")
GROUP="gravebound:owner_persistent"
EVENT="gravebound:enable_owner_persistence"

def apply(root:Path)->list[str]:
    folder=root/"src"/"BP"/"entities"
    changed=[]
    for name in DESPAWNABLE:
        path=folder/f"{name}.json"
        if not path.is_file():raise RuntimeError(f"Missing owner-capable entity: {path}")
        data=json.loads(path.read_text(encoding="utf-8"))
        entity=data["minecraft:entity"]
        if "minecraft:despawn" not in entity.get("components",{}):
            raise RuntimeError(f"{name} should retain its natural despawn component")
        entity.setdefault("component_groups",{})[GROUP]={"minecraft:persistent":{}}
        entity.setdefault("events",{})[EVENT]={"add":{"component_groups":[GROUP]}}
        path.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
        changed.append(name)
    return changed

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--root",type=Path,required=True);a=p.parse_args()
    print("Owner persistence enabled on binding for: "+", ".join(apply(a.root)))
