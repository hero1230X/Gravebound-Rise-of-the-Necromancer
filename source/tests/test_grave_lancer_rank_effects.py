"""Grave Lancer rank effects, selectors, and mount/lance locator regression tests."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RP = ROOT / "src" / "RP"
BP = ROOT / "src" / "BP"


def test_grave_lancer_rank_effects_are_variant_gated():
    client = json.loads((RP / "entity/grave_lancer.entity.json").read_text())
    desc = client["minecraft:client_entity"]["description"]
    scripts = desc["scripts"]["animate"]
    assert {"champion_spark": "query.is_variant(2) || query.is_variant(14) || query.is_variant(15)"} in scripts
    assert {"legendary_wake": "(query.is_variant(3) || query.is_variant(34) || query.is_variant(35)) && query.modified_move_speed > 0.02"} in scripts
    assert desc["particle_effects"]["grave_lancer_champion_spark"] == "gravebound:grave_lancer_champion_spark"
    assert desc["particle_effects"]["grave_lancer_legendary_wake"] == "gravebound:grave_lancer_legendary_wake"


def test_grave_lancer_lance_and_mount_locators_exist_on_all_meshes():
    for filename, expected in (("grave_lancer.geo.json", 4), ("grave_lancer_evolution.geo.json", 7)):
        geometries = json.loads((RP / "models/entity" / filename).read_text())["minecraft:geometry"]
        assert len(geometries) == expected
        for geometry in geometries:
            bones = {bone["name"]: bone for bone in geometry["bones"]}
            assert bones["lance"]["locators"]["grave_lancer_lance_tip"]["offset"] == [0, 9, -20]
            assert bones["mount_body"]["locators"]["grave_lancer_mount_wake"]["offset"] == [0, 2, 14]


def test_grave_lancer_particle_animation_events_resolve_to_their_locators():
    animations = json.loads((RP / "animations/gravebound.animation.json").read_text())["animations"]
    for key, effect, locator, expected_events in (
        ("animation.gravebound.grave_lancer.champion_spark", "grave_lancer_champion_spark", "grave_lancer_lance_tip", 3),
        ("animation.gravebound.grave_lancer.legendary_wake", "grave_lancer_legendary_wake", "grave_lancer_mount_wake", 2),
    ):
        events = animations[key]["particle_effects"].values()
        assert len(list(events)) == expected_events
        assert all(event["effect"] == effect and event["locator"] == locator for event in animations[key]["particle_effects"].values())


def test_grave_lancer_particle_files_use_existing_particle_textures():
    for filename, identifier in (
        ("grave_lancer_champion_spark.particle.json", "gravebound:grave_lancer_champion_spark"),
        ("grave_lancer_legendary_wake.particle.json", "gravebound:grave_lancer_legendary_wake"),
    ):
        particle = json.loads((RP / "particles" / filename).read_text())["particle_effect"]
        assert particle["description"]["identifier"] == identifier
        texture = particle["description"]["basic_render_parameters"]["texture"]
        assert (RP / (texture + ".png")).is_file()


def test_grave_lancer_variant_values_match_behavior_entity():
    groups = json.loads((BP / "entities/grave_lancer.json").read_text())["minecraft:entity"]["component_groups"]
    expected = {
        "gravebound:champion": 2,
        "gravebound:legendary": 3,
        "gravebound:champion_veil_stalker": 14,
        "gravebound:champion_riftblade": 15,
        "gravebound:legendary_veil_stalker": 34,
        "gravebound:legendary_riftblade": 35,
    }
    for group, value in expected.items():
        assert groups[group]["minecraft:variant"]["value"] == value
