"""Grave Seraph rank effect regression checks."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
RP=ROOT/"src"/"RP"
BP=ROOT/"src"/"BP"

def read(path):
    return json.loads(path.read_text())

def test_rank_selectors_and_animation_bindings():
    d=read(RP/"entity/grave_seraph.entity.json")["minecraft:client_entity"]["description"]
    assert {"seraph_champion_aura":"query.is_variant(2) || query.is_variant(18) || query.is_variant(19)"} in d["scripts"]["animate"]
    assert {"seraph_legendary_celestial":"query.is_variant(3) || query.is_variant(38) || query.is_variant(39)"} in d["scripts"]["animate"]
    assert d["animations"]["seraph_champion_aura"]=="animation.gravebound.grave_seraph.champion_aura"
    assert d["animations"]["seraph_legendary_celestial"]=="animation.gravebound.grave_seraph.legendary_celestial"

def test_all_seraph_geometries_have_effect_anchors():
    names=["grave_seraph.geo.json","grave_seraph_elite.geo.json","grave_seraph_champion.geo.json","grave_seraph_legendary.geo.json","grave_seraph_evolution.geo.json","grave_seraph_champion_grave_cantor.geo.json","grave_seraph_champion_soul_shepherd.geo.json","grave_seraph_legendary_grave_cantor.geo.json","grave_seraph_legendary_soul_shepherd.geo.json"]
    total=placements=0
    for name in names:
        for g in read(RP/"models/entity"/name)["minecraft:geometry"]:
            total+=1
            bones={b["name"]:b for b in g["bones"]}
            for bone,key in (("reliquary_spine","seraph_core"),("halo_arch","seraph_halo"),("wing_l_high","seraph_wing_left"),("wing_r_high","seraph_wing_right")):
                assert key in bones[bone]["locators"], (name,g["description"]["identifier"],bone,key)
                placements+=1
    assert total==15
    assert placements==60

def test_particle_animations_use_expected_locators():
    a=read(RP/"animations/gravebound.animation.json")["animations"]
    champion=a["animation.gravebound.grave_seraph.champion_aura"]["particle_effects"]
    legendary=a["animation.gravebound.grave_seraph.legendary_celestial"]["particle_effects"]
    assert {v["locator"] for v in champion.values()}=={"seraph_core","seraph_halo"}
    assert {v["locator"] for v in legendary.values()}=={"seraph_core","seraph_halo","seraph_wing_left","seraph_wing_right"}

def test_particle_ids_and_textures():
    for name,ident,texture in (("grave_seraph_champion_mote.particle.json","gravebound:grave_seraph_champion_mote","soul_mote.png"),("grave_seraph_legendary_halo.particle.json","gravebound:grave_seraph_legendary_halo","grave_sigil.png")):
        p=read(RP/"particles"/name)["particle_effect"]
        assert p["description"]["identifier"]==ident
        assert (RP/"textures/particle"/texture).is_file()

def test_base_combat_and_rank_variants_preserved():
    e=read(BP/"entities/grave_seraph.json")["minecraft:entity"]
    assert e["components"]["minecraft:attack"]["damage"]==25
    expected={"gravebound:elite":1,"gravebound:champion":2,"gravebound:legendary":3,"gravebound:champion_grave_cantor":18,"gravebound:legendary_grave_cantor":38,"gravebound:champion_soul_shepherd":19,"gravebound:legendary_soul_shepherd":39}
    for group,value in expected.items():
        assert e["component_groups"][group]["minecraft:variant"]["value"]==value
