"""Hollow King rank effect regression tests."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
RP=ROOT/"src"/"RP"
BP=ROOT/"src"/"BP"
def read(p): return json.loads(p.read_text())
def test_rank_selectors_and_animation_bindings():
 d=read(RP/"entity/hollow_king.entity.json")["minecraft:client_entity"]["description"]
 assert {"hollow_king_champion_aura":"query.is_variant(2) || query.is_variant(20) || query.is_variant(21)"} in d["scripts"]["animate"]
 assert {"hollow_king_legendary_void":"query.is_variant(3) || query.is_variant(40) || query.is_variant(41)"} in d["scripts"]["animate"]
 assert d["animations"]["hollow_king_champion_aura"]=="animation.gravebound.hollow_king.champion_aura"
 assert d["animations"]["hollow_king_legendary_void"]=="animation.gravebound.hollow_king.legendary_void"
def test_all_geometry_definitions_have_effect_anchors():
 names=["hollow_king.geo.json","hollow_king_champion.geo.json","hollow_king_champion_harbinger.geo.json","hollow_king_champion_plague_oracle.geo.json","hollow_king_elite.geo.json","hollow_king_evolution.geo.json","hollow_king_legendary.geo.json","hollow_king_legendary_harbinger.geo.json","hollow_king_legendary_plague_oracle.geo.json"]
 total=placements=0
 for name in names:
  for g in read(RP/"models/entity"/name)["minecraft:geometry"]:
   total+=1; bones={b["name"]:b for b in g["bones"]}
   for bone,key in (("void_throne","hollow_king_core"),("king_mask","hollow_king_mask"),("broken_crown_l","hollow_king_crown"),("orbital_shards","hollow_king_shards"),("scepter_arm","hollow_king_scepter")):
    assert key in bones[bone]["locators"],(name,g["description"]["identifier"],key); placements+=1
 assert total==15 and placements==75
def test_particle_animations_use_expected_locators():
 a=read(RP/"animations/gravebound.animation.json")["animations"]
 assert {v["locator"] for v in a["animation.gravebound.hollow_king.champion_aura"]["particle_effects"].values()}=={"hollow_king_core","hollow_king_shards"}
 assert {v["locator"] for v in a["animation.gravebound.hollow_king.legendary_void"]["particle_effects"].values()}=={"hollow_king_mask","hollow_king_crown","hollow_king_scepter","hollow_king_core"}
def test_particle_ids_and_textures():
 for name,ident,texture in (("hollow_king_champion_soul.particle.json","gravebound:hollow_king_champion_soul","soul_mote.png"),("hollow_king_legendary_void.particle.json","gravebound:hollow_king_legendary_void","grave_sigil.png")):
  p=read(RP/"particles"/name)["particle_effect"]
  assert p["description"]["identifier"]==ident and (RP/"textures/particle"/texture).is_file()
def test_base_combat_and_rank_variants_preserved():
 e=read(BP/"entities/hollow_king.json")["minecraft:entity"]
 assert e["components"]["minecraft:attack"]["damage"]==44
 expected={"gravebound:elite":1,"gravebound:champion":2,"gravebound:legendary":3,"gravebound:champion_harbinger":20,"gravebound:legendary_harbinger":40,"gravebound:champion_plague_oracle":21,"gravebound:legendary_plague_oracle":41}
 for k,v in expected.items(): assert e["component_groups"][k]["minecraft:variant"]["value"]==v
