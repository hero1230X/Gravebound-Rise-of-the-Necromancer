#!/usr/bin/env python3
"""Prepare v2.42.28: prey-aware combat assistance and autonomous hunting squads."""
from __future__ import annotations
import json
from pathlib import Path
VERSION=[2,42,28]
ENTITY_IDS=["abyssal_colossus","archlich","ashen_revenant","bone_archer","crypt_chariot","crypt_guardian","crypt_king","crypt_stalker","death_knight","dread_cavalier","eclipse_abomination","grave_arcanist","grave_knight","grave_lancer","grave_seraph","hollow_king","plague_hierophant","skeletal_thrall","soul_colossus","soul_devourer","soul_reaver","soulweaver","void_revenant","wraith"]
def apply(root:Path)->dict:
    bp=root/"src"/"BP";rp=root/"src"/"RP";manifests={}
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
    checked=0
    for entity_id in ENTITY_IDS:
        path=bp/"entities"/f"{entity_id}.json";data=json.loads(path.read_text(encoding="utf-8"));ent=data["minecraft:entity"]
        groups=ent.get("component_groups",{});events=ent.get("events",{})
        goal=ent.get("components",{}).get("minecraft:behavior.nearest_attackable_target")
        if goal:
            filters=goal.get("entity_types",[{}])[0].get("filters",{})
            if not any(x.get("test")=="has_tag" and x.get("value")=="gb_player_marked_prey" for x in filters.get("any_of",[])):
                raise ValueError(f"{entity_id}: player-marked prey filter missing")
            if entity_id!="soulweaver":
                if "gravebound:hunting_mode" not in groups:raise ValueError(f"{entity_id}: hunting component group missing")
                if "gravebound:enable_hunting" not in events or "gravebound:disable_hunting" not in events:raise ValueError(f"{entity_id}: hunting events missing")
        checked+=1
    main=bp/"scripts"/"main.js";source=main.read_text(encoding="utf-8")
    old="Rise of the Necromancer v2.42.27 initialized."
    new="Rise of the Necromancer v2.42.28 initialized."
    if old in source:source=source.replace(old,new,1)
    elif new not in source:raise ValueError("Startup banner does not match v2.42.27 or v2.42.28")
    for token in ("function openHuntingCommand(player)","function updateHuntingSquads()","function openArmyLootChest(player)","target.addTag(\"gb_player_marked_prey\")"):
        if token not in source:raise ValueError(f"Missing hunting/combat feature: {token}")
    main.write_text(source,encoding="utf-8")
    return {"version":VERSION,"entities_checked":checked,"rp_dependency_matches":matches,"hunting_ai":"verified"}
if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument("--root",type=Path,required=True);args=parser.parse_args()
    print("Prepared v2.42.28:",apply(args.root))
