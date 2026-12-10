#!/usr/bin/env python3
"""Prepare v2.42.31: release version increment after static security/runtime verification."""
from __future__ import annotations
import json
from pathlib import Path

VERSION=[2,42,31]
PREVIOUS=[2,42,30]

def read(path:Path):
    return json.loads(path.read_text(encoding="utf-8"))

def write(path:Path,data):
    path.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")

def apply(root:Path)->dict:
    bp=root/"src"/"BP";rp=root/"src"/"RP"
    if not bp.is_dir() or not rp.is_dir():
        raise RuntimeError(f"Expected src/BP and src/RP under {root}")
    manifests={}
    for pack in (bp,rp):
        path=pack/"manifest.json";data=read(path)
        current=data.get("header",{}).get("version")
        if current not in (PREVIOUS,VERSION):
            raise ValueError(f"{pack.name} manifest must be {PREVIOUS} or {VERSION}, found {current}")
        data["header"]["version"]=VERSION
        for module in data.get("modules",[]):
            if "version" in module:module["version"]=VERSION
        write(path,data);manifests[pack]=data
    bm,rm=manifests[bp],manifests[rp]
    matches=0
    for dep in bm.get("dependencies",[]):
        if dep.get("uuid")==rm["header"]["uuid"]:
            dep["version"]=VERSION;matches+=1
    if matches!=1:
        raise ValueError(f"Expected exactly one BP dependency on RP UUID; found {matches}")
    write(bp/"manifest.json",bm)
    main=bp/"scripts"/"main.js";source=main.read_text(encoding="utf-8")
    old="Rise of the Necromancer v2.42.30 initialized."
    new="Rise of the Necromancer v2.42.31 initialized."
    if old in source:source=source.replace(old,new,1)
    elif new not in source:raise ValueError("Startup banner does not match v2.42.30 or v2.42.31")
    main.write_text(source,encoding="utf-8")
    version_test=root/"tests"/"test_visual_evolution_models.py"
    if version_test.exists():
        test_source=version_test.read_text(encoding="utf-8").replace("[2,42,30]","[2,42,31]")
        version_test.write_text(test_source,encoding="utf-8")
    return {"version":VERSION,"behavior_pack":"updated","resource_pack":"updated","dependency":"verified"}

if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--root",type=Path,required=True)
    args=parser.parse_args()
    print("Prepared v2.42.31:",apply(args.root))
