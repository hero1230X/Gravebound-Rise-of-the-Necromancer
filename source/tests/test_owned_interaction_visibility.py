import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
BP=ROOT/"src"/"BP";RP=ROOT/"src"/"RP"
OWNABLE=(
 "skeletal_thrall","bone_archer","grave_knight","wraith","crypt_guardian","death_knight",
 "soul_colossus","eclipse_abomination","grave_seraph","crypt_king","hollow_king","abyssal_colossus",
 "ashen_revenant","crypt_stalker","soul_devourer","void_revenant","dread_cavalier","grave_lancer",
 "grave_arcanist","soulweaver","soul_reaver","crypt_chariot","plague_hierophant","archlich"
)

def load_entity(name):
 return json.loads((BP/"entities"/f"{name}.json").read_text(encoding="utf-8"))["minecraft:entity"]

def geometry_max_y(path):
 data=json.loads(path.read_text(encoding="utf-8"));values=[]
 for form in data.get("minecraft:geometry",[]):
  for bone in form.get("bones",[]):
   for cube in bone.get("cubes",[]):
    values.append(float(cube["origin"][1])+float(cube["size"][1]))
 assert values,path.name
 return max(values)

def test_all_owner_bound_undead_have_touch_interaction_for_their_owner_only():
 for name in OWNABLE:
  interaction=load_entity(name)["components"]["minecraft:interact"]["interactions"][0]
  assert interaction["interact_text"]=="action.interact.gravebound_command",name
  assert interaction["use_item"] is False and interaction["swing"] is False,name
  assert interaction["cooldown"]>=0.5,name
  filters=interaction["on_interact"]["filters"]["all_of"]
  assert {"test":"is_family","subject":"other","value":"player"} in filters,name
  assert {"test":"is_owner","subject":"other"} in filters,name

def test_approved_model_collision_heights_cover_the_actual_model_forms():
 specs={
  "skeletal_thrall":(3.40,RP/"models"/"entity"/"skeletal_thrall_approved.geo.json"),
  "crypt_guardian":(4.50,RP/"models"/"entity"/"crypt_guardian_approved.geo.json"),
  "bone_archer":(3.15,RP/"models"/"entity"/"bone_archer_evolution.geo.json")
 }
 for name,(height,model) in specs.items():
  box=load_entity(name)["components"]["minecraft:collision_box"]
  assert box["height"]==height,name
  assert box["height"]*16>=geometry_max_y(model),f"{name} collision box clips its evolution geometry"

def test_undead_particle_abilities_no_longer_hide_the_summoned_model():
 script=(BP/"scripts"/"main.js").read_text(encoding="utf-8")
 assert "function handleOwnedUnitInteraction(event)" in script
 assert "world.afterEvents.playerInteractWithEntity.subscribe(handleOwnedUnitInteraction)" in script
 assert 'const next=current==="follow"?"guard":"follow"' in script
 assert "applyCommand(entity,player,next)" in script
 assert 'entity.addEffect("invisibility"' not in script
 assert 'player.addEffect("invisibility"' in script

def test_creator_touch_interaction_label_exists():
 lang=(RP/"texts"/"en_US.lang").read_text(encoding="utf-8")
 assert "action.interact.gravebound_command=Command Undead" in lang

def test_bedrock_script_api_dependencies_are_not_confused_with_pack_version():
 manifest=json.loads((BP/"manifest.json").read_text(encoding="utf-8"))
 dependencies={d.get("module_name"):d.get("version") for d in manifest["dependencies"] if d.get("module_name")}
 assert dependencies.get("@minecraft/server")=="2.11.0"
 assert dependencies.get("@minecraft/server-ui")=="2.3.0"
 rp=json.loads((RP/"manifest.json").read_text(encoding="utf-8"))["header"]
 assert any(d.get("uuid")==rp["uuid"] and d.get("version")==rp["version"] for d in manifest["dependencies"])

# Re-run geometry/collision validations with connected Hunter hips.
