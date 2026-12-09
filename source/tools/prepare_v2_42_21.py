#!/usr/bin/env python3
"""Prepare owner controls, collision bounds and manifests for v2.42.21."""
from __future__ import annotations
import argparse, json
from pathlib import Path
from prepare_v2_42_20 import apply as apply_v220

VERSION=[2,42,21]

def apply(root:Path)->dict:
    result=apply_v220(root)
    bp=root/"src"/"BP"; rp=root/"src"/"RP"
    # The rebuilt Warden reaches 52.08 model units (3.255 blocks); keep its
    # physical hitbox tall enough to contain every base and evolution form.
    for entity_name,height in (("skeletal_thrall",3.4),("crypt_guardian",4.5)):
        entity_path=bp/"entities"/f"{entity_name}.json"
        data=json.loads(entity_path.read_text(encoding="utf-8"))
        data["minecraft:entity"]["components"]["minecraft:collision_box"]["height"]=height
        entity_path.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    for pack in (bp,rp):
        p=pack/"manifest.json"
        manifest=json.loads(p.read_text(encoding="utf-8"))
        manifest["header"]["version"]=VERSION
        for module in manifest.get("modules",[]):
            module["version"]=VERSION
        p.write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
    bm=json.loads((bp/"manifest.json").read_text(encoding="utf-8"))
    rm=json.loads((rp/"manifest.json").read_text(encoding="utf-8"))
    for dep in bm.get("dependencies",[]):
        if dep.get("uuid")==rm["header"]["uuid"]:
            dep["version"]=VERSION
    (bp/"manifest.json").write_text(json.dumps(bm,indent=2)+"\n",encoding="utf-8")
    return result

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--root",type=Path,required=True)
    args=parser.parse_args()
    apply(args.root)
    print("Prepared v2.42.21 manifests; Script API dependencies remain 2.11.0 and 2.3.0.")
