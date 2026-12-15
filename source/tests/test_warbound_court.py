import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NEW={"dread_cavalier","grave_lancer","grave_arcanist","soulweaver"}
def read(p): return json.loads(p.read_text())
def test_new_units_have_behavior_and_client_pairs():
 for n in NEW:
  b=read(ROOT/f"src/BP/entities/{n}.json")["minecraft:entity"]
  c=read(ROOT/f"src/RP/entity/{n}.entity.json")["minecraft:client_entity"]["description"]
  assert b["description"]["identifier"]==c["identifier"]==f"gravebound:{n}"
  assert "minecraft:tameable" in b["components"]
  assert "gravebound:enable_follow_owner" in b["events"]
  assert set(c["render_controllers"])=={"controller.render.gravebound","controller.render.gravebound_evolution"}
def test_models_are_species_specific_and_evolutions_are_not_palette_swaps():
 for n in NEW:
  base=read(ROOT/f"src/RP/models/entity/{n}.geo.json")["minecraft:geometry"]
  evo=read(ROOT/f"src/RP/models/entity/{n}_evolution.geo.json")["minecraft:geometry"]
  assert len(base)==4 and len(evo)==7
  assert len({g["description"]["identifier"] for g in base+evo})==11
  sig={json.dumps([(b["name"],b.get("parent"),b.get("cubes",[])) for b in g["bones"]],sort_keys=True) for g in evo}
  assert len(sig)==7
  assert all(sum(len(b.get("cubes",[])) for b in g["bones"])>=30 for g in base+evo)
def test_registration_and_visual_assets_exist():
 s=(ROOT/"src/BP/scripts/main.js").read_text()
 for n in NEW:
  assert f'gravebound:{n}' in s
  assert f'id:"{n}"' in s
  assert (ROOT/f"src/RP/textures/entity/{n}_forms/standard.png").exists()

def test_combat_roles_and_passive_flyer_configuration():
 s=(ROOT/"src/BP/scripts/main.js").read_text()
 assert 'if(id==="grave_arcanist")return "hexer";' in s
 assert 'if(id==="soulweaver")return "support";' in s
 assert '"gravebound:soulweaver"' in s[s.index('const LEGION_FLYERS'):s.index(');',s.index('const LEGION_FLYERS'))]
 c=read(ROOT/"src/BP/entities/soulweaver.json")["minecraft:entity"]["components"]
 assert all(k in c for k in ("minecraft:can_fly","minecraft:movement.fly","minecraft:navigation.fly","minecraft:behavior.random_fly"))
 assert "minecraft:behavior.melee_attack" not in c and "minecraft:behavior.random_stroll" not in c

def test_pulse_layers_do_not_double_apply():
 s=(ROOT/"src/BP/scripts/main.js").read_text()
 pulse=s[s.index('function abilityPulse'):s.index('function ascendedSpeciesPulse')]
 assert 'if(id==="dread_cavalier")' not in pulse
 assert 'if(id==="grave_arcanist")' not in pulse
 basic=s[s.index('function missingSpeciesPulse'):s.index('function ascendedMissingSpeciesPulse')]
 advanced=s[s.index('function ascendedMissingSpeciesPulse'):s.index('function entityEvolutionVisual') if 'function entityEvolutionVisual' in s else len(s)]
 for n in NEW: assert f'id==="{n}"' in basic and f'id==="{n}"' in advanced

def test_models_have_archetype_specific_silhouette_parts():
 expected={
  "dread_cavalier":{"mount_body","mount_head","rider_leg_l","rider_leg_r","saddle","lance"},
  "grave_lancer":{"mount_body","mount_head","rider_leg_l","rider_leg_r","saddle","lance"},
  "grave_arcanist":{"robe_body","hood","staff","sigil","soul_core"},
  "soulweaver":{"veil_body","veil_hood","veil_tail_l","veil_tail_r","halo","core"}
 }
 for n,required in expected.items():
  geos=read(ROOT/f"src/RP/models/entity/{n}.geo.json")["minecraft:geometry"]
  for geo in geos:
   names={b["name"] for b in geo["bones"]}
   assert required.issubset(names), f"{n}/{geo['description']['identifier']} missing {required-names}"

def test_arcane_units_have_distinct_combat_components():
 a=read(ROOT/"src/BP/entities/grave_arcanist.json")["minecraft:entity"]["components"]
 w=read(ROOT/"src/BP/entities/soulweaver.json")["minecraft:entity"]["components"]
 assert a["minecraft:shooter"]["def"]=="minecraft:shulker_bullet"
 assert "minecraft:behavior.ranged_attack" in a
 assert "minecraft:behavior.ranged_attack" not in w
 assert "minecraft:behavior.nearest_attackable_target" not in w
