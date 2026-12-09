#!/usr/bin/env python3
"""Prepare owner controls, collision bounds and Script API manifest pins for v2.42.19."""
from __future__ import annotations
import argparse, json
from pathlib import Path

OWNABLE=(
 "skeletal_thrall","bone_archer","grave_knight","wraith","crypt_guardian","death_knight",
 "soul_colossus","eclipse_abomination","grave_seraph","crypt_king","hollow_king","abyssal_colossus",
 "ashen_revenant","crypt_stalker","soul_devourer","void_revenant","dread_cavalier","grave_lancer",
 "grave_arcanist","soulweaver","soul_reaver","crypt_chariot","plague_hierophant","archlich"
)
COLLISION_HEIGHTS={"skeletal_thrall":2.70,"crypt_guardian":3.25,"bone_archer":3.15}
OWNER_INTERACTION={
 "interact_text":"action.interact.gravebound_command",
 "cooldown":0.75,"use_item":False,"swing":False,
 "on_interact":{"filters":{"all_of":[
  {"test":"is_family","subject":"other","value":"player"},
  {"test":"is_owner","subject":"other"}
 ]}}
}
SCRIPT_API_VERSIONS={"@minecraft/server":"2.11.0","@minecraft/server-ui":"2.3.0"}

def apply(root:Path)->dict:
 bp=root/"src"/"BP";rp=root/"src"/"RP";folder=bp/"entities"
 if not bp.is_dir() or not rp.is_dir():raise RuntimeError(f"Expected src/BP and src/RP under {root}")
 changed=[];heights={}
 for name in OWNABLE:
  path=folder/f"{name}.json"
  if not path.is_file():raise RuntimeError(f"Missing ownable entity definition: {path}")
  data=json.loads(path.read_text(encoding="utf-8"));entity=data["minecraft:entity"]
  if "minecraft:tameable" not in entity.get("components",{}):
   raise RuntimeError(f"{name} is not tameable, cannot owner-gate its interaction")
  if "gravebound:follow_owner" not in entity.get("component_groups",{}):
   raise RuntimeError(f"{name} has no follow-owner group")
  components=entity.setdefault("components",{})
  components["minecraft:interact"]={"interactions":[dict(OWNER_INTERACTION)]}
  if name in COLLISION_HEIGHTS:
   box=components.setdefault("minecraft:collision_box",{"width":1.0,"height":1.8})
   box["height"]=COLLISION_HEIGHTS[name];heights[name]=box["height"]
  path.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
  changed.append(name)

 # Keep add-on pack dependency on its paired RP version, but never copy the
 # pack version into @minecraft/server or @minecraft/server-ui dependency pins.
 manifest_path=bp/"manifest.json"
 manifest=json.loads(manifest_path.read_text(encoding="utf-8"))
 rp_manifest=json.loads((rp/"manifest.json").read_text(encoding="utf-8"))
 rp_uuid=rp_manifest["header"]["uuid"]
 found=set()
 for dependency in manifest.get("dependencies",[]):
  module=dependency.get("module_name")
  if module in SCRIPT_API_VERSIONS:
   dependency["version"]=SCRIPT_API_VERSIONS[module];found.add(module)
  elif dependency.get("uuid")==rp_uuid:
   dependency["version"]=list(rp_manifest["header"]["version"])
 if found!=set(SCRIPT_API_VERSIONS):
  raise RuntimeError(f"Script module dependencies missing: {set(SCRIPT_API_VERSIONS)-found}")
 manifest_path.write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
 return {"ownable_entities":changed,"collision_heights":heights,"script_api_versions":SCRIPT_API_VERSIONS}

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--root",type=Path,required=True);a=p.parse_args()
 result=apply(a.root)
 print(f"Owner-only tap interaction added to {len(result['ownable_entities'])} undead.")
 print("Collision heights corrected: "+", ".join(f"{k}={v}" for k,v in result["collision_heights"].items()))
 print("Bedrock Script API pins restored: "+", ".join(f"{k}={v}" for k,v in result["script_api_versions"].items()))
