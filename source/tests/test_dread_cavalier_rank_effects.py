"""Dread Cavalier rank particle effects and locator regression coverage."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RP = ROOT / "src" / "RP"
BP = ROOT / "src" / "BP"


def test_dread_cavalier_rank_effects_are_rank_gated_and_resolvable():
    client = json.loads((RP / "entity/dread_cavalier.entity.json").read_text())
    desc = client["minecraft:client_entity"]["description"]
    assert desc["particle_effects"]["dread_cavalier_champion_mote"] == "gravebound:dread_cavalier_champion_mote"
    assert desc["particle_effects"]["dread_cavalier_legendary_wake"] == "gravebound:dread_cavalier_legendary_wake"
    scripts = desc["scripts"]["animate"]
    assert {"champion_aura": "query.is_variant(2) || query.is_variant(10) || query.is_variant(11)"} in scripts
    assert {"legendary_aura": "query.is_variant(3) || query.is_variant(30) || query.is_variant(31)"} in scripts
    assert "champion_aura" in desc["animations"] and "legendary_aura" in desc["animations"]


def test_dread_cavalier_effect_locators_exist_in_every_rank_and_evolution_mesh():
    for filename, expected in (("dread_cavalier.geo.json", 4), ("dread_cavalier_evolution.geo.json", 7)):
        data = json.loads((RP / "models/entity" / filename).read_text())
        geometries = data["minecraft:geometry"]
        assert len(geometries) == expected
        for geometry in geometries:
            locators = next(b for b in geometry["bones"] if b["name"] == "root")["locators"]
            assert "dread_cavalier_lance_tip" in locators
            assert "dread_cavalier_mount_wake" in locators


def test_dread_cavalier_particle_animation_events_match_effect_aliases():
    animations = json.loads((RP / "animations/gravebound.animation.json").read_text())["animations"]
    for key, effect, locator in (
        ("animation.gravebound.dread_cavalier.champion_aura", "dread_cavalier_champion_mote", "dread_cavalier_lance_tip"),
        ("animation.gravebound.dread_cavalier.legendary_aura", "dread_cavalier_legendary_wake", "dread_cavalier_mount_wake"),
    ):
        events = animations[key]["particle_effects"].values()
        assert len(list(events)) == 3
        assert all(event["effect"] == effect and event["locator"] == locator for event in animations[key]["particle_effects"].values())


def test_dread_cavalier_particle_definitions_use_existing_atlas_textures():
    for filename, identifier in (
        ("dread_cavalier_champion_mote.particle.json", "gravebound:dread_cavalier_champion_mote"),
        ("dread_cavalier_legendary_wake.particle.json", "gravebound:dread_cavalier_legendary_wake"),
    ):
        particle = json.loads((RP / "particles" / filename).read_text())["particle_effect"]
        assert particle["description"]["identifier"] == identifier
        texture = particle["description"]["basic_render_parameters"]["texture"]
        assert (RP / (texture + ".png")).is_file()


def test_dread_cavalier_effect_rank_values_match_behavior_entity():
    groups = json.loads((BP / "entities/dread_cavalier.json").read_text())["minecraft:entity"]["component_groups"]
    expected = {"gravebound:champion": 2, "gravebound:legendary": 3, "gravebound:champion_ravager": 10, "gravebound:champion_oathbreaker": 11, "gravebound:legendary_ravager": 30, "gravebound:legendary_oathbreaker": 31}
    for group, value in expected.items():
        assert groups[group]["minecraft:variant"]["value"] == value
