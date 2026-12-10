"""Soul Reaver rank-effect selectors, mounted locators, and particle references."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
RP = ROOT / "src" / "RP"
BP = ROOT / "src" / "BP"

def test_rank_effect_selectors_match_behavior_variants():
    desc = json.loads((RP / "entity/soul_reaver.entity.json").read_text())["minecraft:client_entity"]["description"]
    scripts = desc["scripts"]["animate"]
    assert {"champion_reaping": "query.is_variant(2) || query.is_variant(14) || query.is_variant(15)"} in scripts
    assert {"legendary_harvest": "query.is_variant(3) || query.is_variant(34) || query.is_variant(35)"} in scripts
    assert desc["particle_effects"]["soul_reaver_champion_mote"] == "gravebound:soul_reaver_champion_mote"
    assert desc["particle_effects"]["soul_reaver_legendary_flame"] == "gravebound:soul_reaver_legendary_flame"

def test_mounted_reliquary_and_scythe_locators_cover_all_meshes():
    for filename, expected in (("soul_reaver.geo.json", 4), ("soul_reaver_evolution.geo.json", 7)):
        geometries = json.loads((RP / "models/entity" / filename).read_text())["minecraft:geometry"]
        assert len(geometries) == expected
        for geometry in geometries:
            bones = {bone["name"]: bone for bone in geometry["bones"]}
            assert bones["soul_reliquary"]["locators"]["soul_reaver_reliquary"]["offset"] == [0, 0, 0]
            assert bones["scythe"]["locators"]["soul_reaver_scythe"]["offset"] == [22, 25, -5]

def test_rank_animation_events_target_mounted_effect_points():
    animations = json.loads((RP / "animations/gravebound.animation.json").read_text())["animations"]
    for key, effect, locators, count in (
        ("animation.gravebound.soul_reaver.champion_reaping", "soul_reaver_champion_mote", {"soul_reaver_reliquary", "soul_reaver_scythe"}, 3),
        ("animation.gravebound.soul_reaver.legendary_harvest", "soul_reaver_legendary_flame", {"soul_reaver_reliquary", "soul_reaver_scythe"}, 4),
    ):
        events = list(animations[key]["particle_effects"].values())
        assert len(events) == count
        assert all(event["effect"] == effect and event["locator"] in locators for event in events)
        assert {event["locator"] for event in events} == locators

def test_particle_ids_and_existing_textures_are_valid():
    for filename, identifier, texture in (
        ("soul_reaver_champion_mote.particle.json", "gravebound:soul_reaver_champion_mote", "textures/particle/soul_mote.png"),
        ("soul_reaver_legendary_flame.particle.json", "gravebound:soul_reaver_legendary_flame", "textures/particle/wraith_flame.png"),
    ):
        particle_data = json.loads((RP / "particles" / filename).read_text())["particle_effect"]
        assert particle_data["description"]["identifier"] == identifier
        assert particle_data["description"]["basic_render_parameters"]["texture"] + ".png" == texture
        assert (RP / texture).is_file()

def test_existing_combat_rank_stats_and_mounted_melee_role_are_preserved():
    entity = json.loads((BP / "entities/soul_reaver.json").read_text())["minecraft:entity"]
    assert entity["description"]["identifier"] == "gravebound:soul_reaver"
    assert entity["components"]["minecraft:attack"]["damage"] == 24
    assert entity["components"]["minecraft:behavior.melee_attack"]["priority"] == 3
    assert entity["components"]["minecraft:navigation.walk"]
    groups = entity["component_groups"]
    for key, variant in (("gravebound:elite",1),("gravebound:champion",2),("gravebound:legendary",3),("gravebound:champion_ravager",10),("gravebound:legendary_ravager",30),("gravebound:champion_oathbreaker",11),("gravebound:legendary_oathbreaker",31)):
        assert groups[key]["minecraft:variant"]["value"] == variant
