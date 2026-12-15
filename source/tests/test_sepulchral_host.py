import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NEW={"soul_reaver","crypt_chariot","plague_hierophant","archlich"}
def read(p): return json.loads(p.read_text())
def test_behavior_client_entity_pairs_and_follow_contract():
 for n in NEW:
  b=read(ROOT/f"src/BP/entities/{n}.json")["minecraft:entity"]
  c=read(ROOT/f"src/RP/entity/{n}.entity.json")["minecraft:client_entity"]["description"]
  assert b["description"]["identifier"]==c["identifier"]==f"gravebound:{n}"
  assert "minecraft:tameable" in b["components"] and "gravebound:enable_follow_owner" in b["events"]
  assert set(c["render_controllers"])=={"controller.render.gravebound","controller.render.gravebound_evolution"}
def test_each_species_has_four_rank_and_seven_distinct_evolution_meshes():
 for n in NEW:
  base=read(ROOT/f"src/RP/models/entity/{n}.geo.json")["minecraft:geometry"]
  evo=read(ROOT/f"src/RP/models/entity/{n}_evolution.geo.json")["minecraft:geometry"]
  assert len(base)==4 and len(evo)==7
  sig={json.dumps([(b["name"],b.get("parent"),b.get("cubes",[])) for b in g["bones"]],sort_keys=True) for g in evo}
  assert len(sig)==7
  for g in base+evo: assert sum(len(b.get("cubes",[])) for b in g["bones"])>=35
  assert len({g["description"]["identifier"] for g in base+evo})==11
def test_new_skeletons_are_archetype_specific():
 expected={"soul_reaver":{"steed_body","rider_helm","scythe","mantle","soul_reliquary"},"crypt_chariot":{"steed_l_body","steed_r_body","wheel_l","wheel_r","chariot_coffin","launcher_arm","banner"},"plague_hierophant":{"beak","censer_chain","censer","bell_l","plague_staff"},"archlich":{"crown","upper_arm_l","upper_arm_r","lower_arm_l","lower_arm_r","halo","orb_top"}}
 for n,required in expected.items():
  for g in read(ROOT/f"src/RP/models/entity/{n}.geo.json")["minecraft:geometry"]:
   names={b["name"] for b in g["bones"]};assert required<=names,(n,required-names)
def test_registration_assets_animations_and_ai():
 s=(ROOT/"src/BP/scripts/main.js").read_text(); a=read(ROOT/"src/RP/animations/gravebound.animation.json")["animations"]
 for n in NEW:
  assert f'id:"{n}"' in s and f'gravebound:{n}' in s
  assert (ROOT/f"src/RP/textures/entity/{n}_forms/standard.png").exists()
  c=read(ROOT/f"src/RP/entity/{n}.entity.json")["minecraft:client_entity"]["description"]
  for aid in c["animations"].values(): assert aid in a
  for alias,path in c["textures"].items(): assert (ROOT/"src/RP"/(path+".png")).exists(),(n,alias,path)
  for alias,gid in c["geometry"].items(): assert any(g["description"]["identifier"]==gid for f in (ROOT/"src/RP/models/entity").glob("*.geo.json") for g in read(f)["minecraft:geometry"]),(n,alias,gid)
def test_specialized_roles_and_flight():
 s=(ROOT/"src/BP/scripts/main.js").read_text()
 assert 'if(id==="grave_lancer"||id==="soul_reaver")return "skirmisher";' in s
 assert 'if(id==="crypt_chariot")return "artillery";' in s
 assert 'if(id==="plague_hierophant"||id==="archlich")return "hexer";' in s
 a=read(ROOT/"src/BP/entities/archlich.json")["minecraft:entity"]["components"]
 assert all(k in a for k in ("minecraft:can_fly","minecraft:movement.fly","minecraft:navigation.fly","minecraft:behavior.random_fly","minecraft:behavior.ranged_attack"))
 c=read(ROOT/"src/BP/entities/crypt_chariot.json")["minecraft:entity"]["components"]
 assert "minecraft:shooter" in c and "minecraft:behavior.ranged_attack" in c and c["minecraft:collision_box"]["width"]>=3
