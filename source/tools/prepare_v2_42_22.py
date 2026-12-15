#!/usr/bin/env python3
"""Prepare owner controls, collision bounds and manifests for v2.42.22."""
from __future__ import annotations
import argparse, json
from pathlib import Path
from prepare_v2_42_21 import apply as apply_v221

VERSION=[2,42,22]

def apply(root:Path)->dict:
    result=apply_v221(root)
    bp=root/"src"/"BP"; rp=root/"src"/"RP"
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
    print("Prepared v2.42.22 manifests; Script API dependencies remain 2.11.0 and 2.3.0.")
