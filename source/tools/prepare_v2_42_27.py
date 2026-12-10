#!/usr/bin/env python3
"""Prepare v2.42.27: disciplined owned movement and anchored guard patrol."""
from __future__ import annotations
import json
from pathlib import Path
VERSION=[2,42,27]
ENTITY_IDS=["abyssal_colossus","archlich","ashen_revenant","bone_archer","crypt_chariot","crypt_guardian","crypt_king","crypt_stalker","death_knight","dread_cavalier","eclipse_abomination","grave_arcanist","grave_knight","grave_lancer","grave_seraph","hollow_king","plague_hierophant","skeletal_thrall","soul_colossus","soul_devourer","soul_reaver","soulweaver","void_revenant","wraith"]
def apply(root:Path)->dict:
    bp=root/"src"/"BP";rp=root/"src"/"RP"
    manifests={}
    for pack in (bp,rp):
        path=pack/"manifest.json";data=json.loads(path.read_text(encoding="utf-8"))
        data["header"]["version"]=VERSION
        for module in data.get("modules",[]):
            if "version" in module:module["version"]=VERSION
        path.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8");manifests[pack]=data
    bm,rm=manifests[bp],manifests[rp]
    matches=0
    for dep in bm.get("dependencies",[]):
        if dep.get("uuid")==rm["header"]["uuid"]:dep["version"]=VERSION;matches+=1
    if matches!=1:raise ValueError(f"Expected exactly one BP dependency on RP UUID; found {matches}")
    (bp/"manifest.json").write_text(json.dumps(bm,indent=2)+"\n",encoding="utf-8")
    changed=0
    for entity_id in ENTITY_IDS:
        path=bp/"entities"/f"{entity_id}.json";data=json.loads(path.read_text(encoding="utf-8"))
        components=data["minecraft:entity"].get("components",{})
        if components.pop("minecraft:behavior.random_stroll",None) is not None:changed+=1
        path.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    main=bp/"scripts"/"main.js";source=main.read_text(encoding="utf-8")
    old="Rise of the Necromancer v2.42.26 initialized."
    new="Rise of the Necromancer v2.42.27 initialized."
    if old in source:source=source.replace(old,new,1)
    elif new not in source and "Rise of the Necromancer v2.42.28 initialized." not in source:raise ValueError("Startup banner does not match v2.42.26, v2.42.27 or v2.42.28")
    main.write_text(source,encoding="utf-8")
    return {"version":VERSION,"entities_without_random_stroll":len(ENTITY_IDS),"components_removed":changed,"rp_dependency_matches":matches}
if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument("--root",type=Path,required=True);args=parser.parse_args()
    print("Prepared v2.42.27:",apply(args.root))
