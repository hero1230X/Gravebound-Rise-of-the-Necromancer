"""Grave Arcanist rank effects, selectors, and soul-core/sigil locator tests."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RP = ROOT / "src" / "RP"
BP = ROOT / "src" / "BP"


def test_grave_arcanist_effects_are_gated_to_champion_and_legendary_variants():
    client = json.loads((RP / "entity/grave_arcanist.entity.json").read_text())
    desc = client["minecraft:client_entity"]["description"]
    scripts = desc["scripts"]["animate"]
    assert {"champion_mote": "query.is_variant(2) || query.is_variant(16) || query.is_variant(17)"} in scripts
    assert {"legendary_sigil": "query.is_variant(3) || query.is_variant(36) || query.is_variant(37)"} in scripts
    assert desc["particle_effects"]["grave_arcanist_champion_mote"] == "gravebound:grave_arcanist_champion_mote"
    assert desc["particle_effects"]["grave_arcanist_legendary_sigil"] == "gravebound:grave_arcanist_legendary_sigil"


def test_grave_arcanist_locators_exist_on_all_rank_and_evolution_meshes():
    for filename, expected in (("grave_arcanist.geo.json", 4), ("grave_arcanist_evolution.geo.json", 7)):
        geometries = json.loads((RP / "models/entity" / filename).read_text())["minecraft:geometry"]
        assert len(geometries) == expected
        for geometry in geometries:
            bones = {bone["name"]: bone for bone in geometry["bones"]}
            assert bones["soul_core"]["locators"]["grave_arcanist_core"]["offset"] == [0, 0, 0]
            assert bones["sigil"]["locators"]["grave_arcanist_sigil"]["offset"] == [0, 0, 0]


def test_grave_arcanist_particle_animation_events_use_expected_locators():
    animations = json.loads((RP / "animations/gravebound.animation.json").read_text())["animations"]
    for key, effect, locator, count in (
        ("animation.gravebound.grave_arcanist.champion_mote", "grave_arcanist_champion_mote", "grave_arcanist_core", 3),
        ("animation.gravebound.grave_arcanist.legendary_sigil", "grave_arcanist_legendary_sigil", "grave_arcanist_sigil", 4),
    ):
        events = list(animations[key]["particle_effects"].values())
        assert len(events) == count
        assert all(e["effect"] == effect and e["locator"] == locator for e in events)


def test_grave_arcanist_particle_files_resolve_existing_textures():
    for filename, identifier in (
        ("grave_arcanist_champion_mote.particle.json", "gravebound:grave_arcanist_champion_mote"),
        ("grave_arcanist_legendary_sigil.particle.json", "gravebound:grave_arcanist_legendary_sigil"),
    ):
        particle = json.loads((RP / "particles" / filename).read_text())["particle_effect"]
        assert particle["description"]["identifier"] == identifier
        texture = particle["description"]["basic_render_parameters"]["texture"]
        assert (RP / (texture + ".png")).is_file()


def test_grave_arcanist_rank_values_match_behavior_entity():
    groups = json.loads((BP / "entities/grave_arcanist.json").read_text())["minecraft:entity"]["component_groups"]
    expected = {
        "gravebound:champion": 2,
        "gravebound:legendary": 3,
        "gravebound:champion_soul_sniper": 16,
        "gravebound:champion_bone_ballista": 17,
        "gravebound:legendary_soul_sniper": 36,
        "gravebound:legendary_bone_ballista": 37,
    }
    for group, value in expected.items():
        assert groups[group]["minecraft:variant"]["value"] == value
