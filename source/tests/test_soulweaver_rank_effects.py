"""Soulweaver rank effect selector, geometry locator, and particle reference tests."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
RP = ROOT / "src" / "RP"
BP = ROOT / "src" / "BP"

def test_soulweaver_rank_effect_selectors_match_behavior_variants():
    desc = json.loads((RP / "entity/soulweaver.entity.json").read_text())["minecraft:client_entity"]["description"]
    scripts = desc["scripts"]["animate"]
    assert {"champion_mote": "query.is_variant(2) || query.is_variant(10) || query.is_variant(11)"} in scripts
    assert {"legendary_halo": "query.is_variant(3) || query.is_variant(30) || query.is_variant(31)"} in scripts
    assert desc["particle_effects"]["soulweaver_champion_mote"] == "gravebound:soulweaver_champion_mote"
    assert desc["particle_effects"]["soulweaver_legendary_halo"] == "gravebound:soulweaver_legendary_halo"

def test_soulweaver_core_and_halo_locators_cover_all_eleven_meshes():
    for filename, expected in (("soulweaver.geo.json", 4), ("soulweaver_evolution.geo.json", 7)):
        geometries = json.loads((RP / "models/entity" / filename).read_text())["minecraft:geometry"]
        assert len(geometries) == expected
        for geometry in geometries:
            bones = {bone["name"]: bone for bone in geometry["bones"]}
            assert bones["core"]["locators"]["soulweaver_core"]["offset"] == [0, 0, 0]
            assert bones["halo"]["locators"]["soulweaver_halo"]["offset"] == [0, 0, 0]

def test_soulweaver_animation_events_use_the_correct_locators():
    animations = json.loads((RP / "animations/gravebound.animation.json").read_text())["animations"]
    for key, effect, locator, count in (
        ("animation.gravebound.soulweaver.champion_mote", "soulweaver_champion_mote", "soulweaver_core", 3),
        ("animation.gravebound.soulweaver.legendary_halo", "soulweaver_legendary_halo", "soulweaver_halo", 4),
    ):
        events = list(animations[key]["particle_effects"].values())
        assert len(events) == count
        assert all(event["effect"] == effect and event["locator"] == locator for event in events)

def test_soulweaver_particle_textures_exist_and_identifiers_match():
    for filename, identifier, texture in (
        ("soulweaver_champion_mote.particle.json", "gravebound:soulweaver_champion_mote", "textures/particle/soul_mote.png"),
        ("soulweaver_legendary_halo.particle.json", "gravebound:soulweaver_legendary_halo", "textures/particle/wraith_flame.png"),
    ):
        particle = json.loads((RP / "particles" / filename).read_text())["particle_effect"]
        assert particle["description"]["identifier"] == identifier
        texture_ref = particle["description"]["basic_render_parameters"]["texture"] + ".png"
        assert texture_ref == texture
        assert (RP / texture_ref).is_file()

def test_soulweaver_remains_flying_undead_and_rank_stats_are_unchanged():
    entity = json.loads((BP / "entities/soulweaver.json").read_text())["minecraft:entity"]
    assert "minecraft:can_fly" in entity["components"]
    assert "minecraft:navigation.fly" in entity["components"]
    assert entity["description"]["identifier"] == "gravebound:soulweaver"
    assert entity["component_groups"]["gravebound:champion"]["minecraft:variant"]["value"] == 2
    assert entity["component_groups"]["gravebound:legendary"]["minecraft:variant"]["value"] == 3
