"""Abyssal Colossus rank-effect regression checks."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
RP=ROOT/"src"/"RP"
BP=ROOT/"src"/"BP"
def read(p): return json.loads(p.read_text())
def test_rank_selectors_and_bindings():
 d=read(RP/"entity/abyssal_colossus.entity.json")["minecraft:client_entity"]["description"]
 assert {"abyssal_colossus_champion_depth":"query.is_variant(2) || query.is_variant(20) || query.is_variant(21)"} in d["scripts"]["animate"]
 assert {"abyssal_colossus_legendary_tide":"query.is_variant(3) || query.is_variant(40) || query.is_variant(41)"} in d["scripts"]["animate"]
 assert d["animations"]["abyssal_colossus_champion_depth"]=="animation.gravebound.abyssal_colossus.champion_depth"
 assert d["animations"]["abyssal_colossus_legendary_tide"]=="animation.gravebound.abyssal_colossus.legendary_tide"
def test_all_geometry_definitions_have_effect_anchors():
 names=["abyssal_colossus.geo.json","abyssal_colossus_elite.geo.json","abyssal_colossus_champion.geo.json","abyssal_colossus_legendary.geo.json","abyssal_colossus_evolution.geo.json","abyssal_colossus_champion_harbinger.geo.json","abyssal_colossus_champion_plague_oracle.geo.json","abyssal_colossus_legendary_harbinger.geo.json","abyssal_colossus_legendary_plague_oracle.geo.json"]
 total=placements=0
 for name in names:
  for g in read(RP/"models/entity"/name)["minecraft:geometry"]:
   total+=1; bones={b["name"]:b for b in g["bones"]}
   for bone,key in (("leviathan_spine","abyssal_core"),("maw_ring","abyssal_maw"),("crown_fins","abyssal_crown"),("abyssal_spines","abyssal_spines")):
    assert key in bones[bone]["locators"],(name,g["description"]["identifier"],key);placements+=1
 assert total==15 and placements==60
def test_particle_animation_coverage():
 a=read(RP/"animations/gravebound.animation.json")["animations"]
 assert {v["locator"] for v in a["animation.gravebound.abyssal_colossus.champion_depth"]["particle_effects"].values()}=={"abyssal_core","abyssal_maw"}
 assert {v["locator"] for v in a["animation.gravebound.abyssal_colossus.legendary_tide"]["particle_effects"].values()}=={"abyssal_core","abyssal_maw","abyssal_crown","abyssal_spines"}
 for name,ident,texture in (("abyssal_colossus_champion_mote.particle.json","gravebound:abyssal_colossus_champion_mote","soul_mote.png"),("abyssal_colossus_legendary_abyss.particle.json","gravebound:abyssal_colossus_legendary_abyss","grave_sigil.png")):
  p=read(RP/"particles"/name)["particle_effect"]
  assert p["description"]["identifier"]==ident and (RP/"textures/particle"/texture).is_file()
def test_behavior_combat_and_rank_variants_preserved():
 e=read(BP/"entities/abyssal_colossus.json")["minecraft:entity"]
 assert e["components"]["minecraft:attack"]["damage"]==52
 expected={"gravebound:elite":1,"gravebound:champion":2,"gravebound:legendary":3,"gravebound:champion_harbinger":20,"gravebound:legendary_harbinger":40,"gravebound:champion_plague_oracle":21,"gravebound:legendary_plague_oracle":41}
 for k,v in expected.items(): assert e["component_groups"][k]["minecraft:variant"]["value"]==v
