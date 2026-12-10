"""Crypt King Champion/Legendary rank effect regression tests."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
RP=ROOT/"src"/"RP"
BP=ROOT/"src"/"BP"
def read(p): return json.loads(p.read_text())
def test_rank_selectors_and_animation_bindings():
 d=read(RP/"entity/crypt_king.entity.json")["minecraft:client_entity"]["description"]
 assert {"crypt_king_champion_aura":"query.is_variant(2) || query.is_variant(12) || query.is_variant(13)"} in d["scripts"]["animate"]
 assert {"crypt_king_legendary_crown":"query.is_variant(3) || query.is_variant(32) || query.is_variant(33)"} in d["scripts"]["animate"]
 assert d["animations"]["crypt_king_champion_aura"]=="animation.gravebound.crypt_king.champion_aura"
 assert d["animations"]["crypt_king_legendary_crown"]=="animation.gravebound.crypt_king.legendary_crown"
def test_all_geometry_definitions_have_anchors():
 names=["crypt_king.geo.json","crypt_king_elite.geo.json","crypt_king_champion.geo.json","crypt_king_legendary.geo.json","crypt_king_evolution.geo.json","crypt_king_champion_bastion.geo.json","crypt_king_champion_grave_sentinel.geo.json","crypt_king_legendary_bastion.geo.json","crypt_king_legendary_grave_sentinel.geo.json"]
 total=placements=0
 for name in names:
  for g in read(RP/"models/entity"/name)["minecraft:geometry"]:
   total+=1; bones={b["name"]:b for b in g["bones"]}
   for bone,key in (("throne_ribcage","crypt_king_core"),("crown_arch","crypt_king_crown"),("royal_pillar_l","crypt_king_pillar_left"),("royal_pillar_r","crypt_king_pillar_right")):
    assert key in bones[bone]["locators"],(name,g["description"]["identifier"],key); placements+=1
 assert total==15 and placements==60
def test_animation_locators_and_particle_assets():
 a=read(RP/"animations/gravebound.animation.json")["animations"]
 for key,expected in (("animation.gravebound.crypt_king.champion_aura",{"crypt_king_core","crypt_king_crown"}),("animation.gravebound.crypt_king.legendary_crown",{"crypt_king_crown","crypt_king_core","crypt_king_pillar_left","crypt_king_pillar_right"})):
  assert {v["locator"] for v in a[key]["particle_effects"].values()}==expected
 for name,ident,texture in (("crypt_king_champion_soul.particle.json","gravebound:crypt_king_champion_soul","soul_mote.png"),("crypt_king_legendary_crown.particle.json","gravebound:crypt_king_legendary_crown","grave_sigil.png")):
  p=read(RP/"particles"/name)["particle_effect"]
  assert p["description"]["identifier"]==ident and (RP/"textures/particle"/texture).is_file()
def test_behavior_and_rank_variants_preserved():
 e=read(BP/"entities/crypt_king.json")["minecraft:entity"]
 assert e["components"]["minecraft:attack"]["damage"]==36
 expected={"gravebound:elite":1,"gravebound:champion":2,"gravebound:legendary":3,"gravebound:champion_bastion":12,"gravebound:legendary_bastion":32,"gravebound:champion_grave_sentinel":13,"gravebound:legendary_grave_sentinel":33}
 for k,v in expected.items(): assert e["component_groups"][k]["minecraft:variant"]["value"]==v
