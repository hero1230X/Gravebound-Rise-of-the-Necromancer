"""Eclipse Abomination rank effect regression checks."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; RP=ROOT/"src"/"RP"; BP=ROOT/"src"/"BP"
def test_rank_selectors():
 d=json.loads((RP/"entity/eclipse_abomination.entity.json").read_text())["minecraft:client_entity"]["description"]
 assert {"eclipse_champion_soul":"query.is_variant(2) || query.is_variant(20) || query.is_variant(21)"} in d["scripts"]["animate"]
 assert {"eclipse_legendary_rift":"query.is_variant(3) || query.is_variant(40) || query.is_variant(41)"} in d["scripts"]["animate"]
def test_locators():
 names=["eclipse_abomination.geo.json","eclipse_abomination_elite.geo.json","eclipse_abomination_champion.geo.json","eclipse_abomination_legendary.geo.json","eclipse_abomination_evolution.geo.json","eclipse_abomination_champion_harbinger.geo.json","eclipse_abomination_champion_plague_oracle.geo.json","eclipse_abomination_legendary_harbinger.geo.json","eclipse_abomination_legendary_plague_oracle.geo.json"]
 total=0
 for name in names:
  for g in json.loads((RP/"models/entity"/name).read_text())["minecraft:geometry"]:
   total+=1; b={x["name"]:x for x in g["bones"]}
   for bone,key in (("eclipse_carapace","eclipse_core"),("maw_head","eclipse_maw"),("rupture_tail","eclipse_tail")): assert key in b[bone]["locators"]
 assert total==15
def test_particle_anchors():
 a=json.loads((RP/"animations/gravebound.animation.json").read_text())["animations"]
 for key,expect in (("animation.gravebound.eclipse_abomination.champion_soul",{"eclipse_core","eclipse_maw"}),("animation.gravebound.eclipse_abomination.legendary_rift",{"eclipse_core","eclipse_maw","eclipse_tail"})):
  assert {v["locator"] for v in a[key]["particle_effects"].values()}==expect
def test_particles_and_textures():
 for name,ident,texture in (("eclipse_champion_soul.particle.json","gravebound:eclipse_champion_soul","textures/particle/soul_mote"),("eclipse_legendary_rift.particle.json","gravebound:eclipse_legendary_rift","textures/particle/grave_sigil")):
  p=json.loads((RP/"particles"/name).read_text())["particle_effect"]; assert p["description"]["identifier"]==ident; assert (RP/(texture+".png")).is_file()
def test_combat_and_rank_values():
 e=json.loads((BP/"entities/eclipse_abomination.json").read_text())["minecraft:entity"]; assert e["components"]["minecraft:attack"]["damage"]==32
 expected={"gravebound:elite":1,"gravebound:champion":2,"gravebound:legendary":3,"gravebound:champion_harbinger":20,"gravebound:legendary_harbinger":40,"gravebound:champion_plague_oracle":21,"gravebound:legendary_plague_oracle":41}
 for k,v in expected.items(): assert e["component_groups"][k]["minecraft:variant"]["value"]==v
