#!/usr/bin/env python3
"""Prepare v2.42.30: Bedrock runtime geometry, Molang and rig compatibility fixes."""
from __future__ import annotations
import json
from pathlib import Path

VERSION=[2,42,30]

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
    old="Rise of the Necromancer v2.42.29 initialized."
    new="Rise of the Necromancer v2.42.30 initialized."
    if old in source:source=source.replace(old,new,1)
    elif new not in source:raise ValueError("Startup banner does not match v2.42.29 or v2.42.30")
    main.write_text(source,encoding="utf-8")

    version_test=root/"tests"/"test_visual_evolution_models.py"
    if version_test.exists():
        test_source=version_test.read_text(encoding="utf-8").replace("[2,42,29]","[2,42,30]")
        version_test.write_text(test_source,encoding="utf-8")

    locator_count=0;geometry_count=0;locator_rotations_added=0;locator_files=[]
    for path in (rp/"models"/"entity").glob("*.geo.json"):
        data=read(path);changed=False
        for geometry in data.get("minecraft:geometry",[]):
            geometry_count+=1
            for bone in geometry.get("bones",[]):
                for name,locator in bone.get("locators",{}).items():
                    if isinstance(locator,dict):
                        rotation=locator.get("rotation")
                        if rotation is None:
                            locator["rotation"]=[0,0,0]
                            locator_rotations_added+=1;changed=True
                        elif not isinstance(rotation,list) or len(rotation)!=3 or not all(isinstance(v,(int,float)) and not isinstance(v,bool) for v in rotation):
                            raise ValueError(f"{path.name}:{geometry['description']['identifier']}:{bone['name']}:{name} has invalid rotation")
                    elif not isinstance(locator,list) or len(locator)!=3 or not all(isinstance(v,(int,float)) and not isinstance(v,bool) for v in locator):
                        raise ValueError(f"{path.name}:{geometry['description']['identifier']}:{bone['name']}:{name} invalid compact locator")
                    locator_count+=1
        if changed:
            write(path,data);locator_files.append(path.name)

    animation_data=read(rp/"animations"/"gravebound.animation.json")["animations"]
    for name,animation in animation_data.items():
        if animation.get("bones")=={}:
            raise ValueError(f"{name}: empty animation bone map")
    clients={}
    for path in (rp/"entity").glob("*.entity.json"):
        source=path.read_text(encoding="utf-8")
        if "query.is_variant(" in source:
            raise ValueError(f"{path.name}: unsupported query.is_variant remains")
        clients[path.stem.replace(".entity","")]=read(path)["minecraft:client_entity"]["description"]

    geometry_by_id={}
    for path in (rp/"models"/"entity").glob("*.geo.json"):
        for geometry in read(path).get("minecraft:geometry",[]):
            geometry_by_id[geometry["description"]["identifier"]]={b["name"] for b in geometry.get("bones",[])}

    for entity_id in ("skeletal_thrall","bone_archer"):
        description=clients[entity_id]
        for geometry_id in set(description.get("geometry",{}).values()):
            available=geometry_by_id.get(geometry_id)
            if available is None:raise ValueError(f"{entity_id}: missing geometry {geometry_id}")
            for animation_id in description.get("animations",{}).values():
                animated=set((animation_data[animation_id].get("bones") or {}))
                missing=animated-available
                if missing:raise ValueError(f"{entity_id}:{geometry_id}:{animation_id} missing bones {sorted(missing)}")

    archer=clients["bone_archer"]
    for geometry_id in set(archer.get("geometry",{}).values()):
        if not geometry_id.startswith("geometry.gravebound.bone_archer"):
            continue
        bones=None
        for path in (rp/"models"/"entity").glob("*.geo.json"):
            candidate=next((g for g in read(path).get("minecraft:geometry",[]) if g["description"]["identifier"]==geometry_id),None)
            if candidate is not None:
                bones={b["name"]:b for b in candidate.get("bones",[])};break
        if bones is None:raise ValueError(f"Bone Archer geometry missing: {geometry_id}")
        for part in ("oathbow_stave","bowstring","drawn_arrow"):
            if part not in bones or bones[part].get("parent")!="arm_bow":
                raise ValueError(f"{geometry_id}:{part} must follow arm_bow")

    return {
        "version":VERSION,
        "geometry_definitions":geometry_count,
        "locators_checked":locator_count,\n        "locator_rotations_added":locator_rotations_added,\n        "locator_files_repaired":locator_files,
        "client_entities_checked":len(clients),
        "runtime_fixes":"locator rotations, non-empty animation maps, supported variant query, Thrall and Bone Archer rig coverage"
    }

if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--root",type=Path,required=True)
    args=parser.parse_args()
    print("Prepared v2.42.30:",apply(args.root))
