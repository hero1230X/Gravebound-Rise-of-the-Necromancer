"""Crypt Chariot rank-effect regression checks."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RP = ROOT / "src" / "RP"
BP = ROOT / "src" / "BP"


def test_rank_selectors_and_particle_bindings_cover_doctrines():
    desc = json.loads((RP / "entity/crypt_chariot.entity.json").read_text())["minecraft:client_entity"]["description"]
    assert {"champion_siege_charge": "query.is_variant(2) || query.is_variant(16) || query.is_variant(17)"} in desc["scripts"]["animate"]
    assert {"legendary_gravewake": "query.is_variant(3) || query.is_variant(36) || query.is_variant(37)"} in desc["scripts"]["animate"]
    assert desc["particle_effects"]["crypt_chariot_champion_sigil"] == "gravebound:crypt_chariot_champion_sigil"
    assert desc["particle_effects"]["crypt_chariot_legendary_wake"] == "gravebound:crypt_chariot_legendary_wake"


def test_sigil_launcher_and_wheel_locators_cover_all_meshes():
    specs = (("crypt_chariot.geo.json", 4), ("crypt_chariot_evolution.geo.json", 7))
    for filename, expected in specs:
        geometries = json.loads((RP / "models/entity" / filename).read_text())["minecraft:geometry"]
        assert len(geometries) == expected
        for geometry in geometries:
            bones = {bone["name"]: bone for bone in geometry["bones"]}
            for bone, locator in (
                ("sigil", "crypt_chariot_sigil"),
                ("launcher_arm", "crypt_chariot_muzzle"),
                ("wheel_l", "crypt_chariot_wheel_left"),
                ("wheel_r", "crypt_chariot_wheel_right"),
            ):
                assert locator in bones[bone]["locators"]


def test_rank_animation_events_use_the_correct_chariot_anchors():
    animations = json.loads((RP / "animations/gravebound.animation.json").read_text())["animations"]
    for key, effect, expected in (
        ("animation.gravebound.crypt_chariot.champion_siege_charge", "crypt_chariot_champion_sigil", {"crypt_chariot_sigil", "crypt_chariot_muzzle"}),
        ("animation.gravebound.crypt_chariot.legendary_gravewake", "crypt_chariot_legendary_wake", {"crypt_chariot_sigil", "crypt_chariot_muzzle", "crypt_chariot_wheel_left", "crypt_chariot_wheel_right"}),
    ):
        events = list(animations[key]["particle_effects"].values())
        assert {event["locator"] for event in events} == expected
        assert all(event["effect"] == effect for event in events)


def test_particle_ids_and_texture_paths_exist():
    for filename, identifier, texture in (
        ("crypt_chariot_champion_sigil.particle.json", "gravebound:crypt_chariot_champion_sigil", "textures/particle/soul_mote"),
        ("crypt_chariot_legendary_wake.particle.json", "gravebound:crypt_chariot_legendary_wake", "textures/particle/wraith_flame"),
    ):
        particle = json.loads((RP / "particles" / filename).read_text())["particle_effect"]
        assert particle["description"]["identifier"] == identifier
        assert particle["description"]["basic_render_parameters"]["texture"] == texture
        assert (RP / (texture + ".png")).is_file()


def test_existing_siege_role_and_rank_values_are_preserved():
    entity = json.loads((BP / "entities/crypt_chariot.json").read_text())["minecraft:entity"]
    assert entity["description"]["identifier"] == "gravebound:crypt_chariot"
    assert entity["components"]["minecraft:shooter"]["def"] == "minecraft:shulker_bullet"
    assert entity["components"]["minecraft:behavior.ranged_attack"]["priority"] == 3
    assert entity["components"]["minecraft:collision_box"]["width"] == 3.4
    groups = entity["component_groups"]
    for key, variant in (("gravebound:elite",1),("gravebound:champion",2),("gravebound:legendary",3),("gravebound:champion_soul_sniper",10),("gravebound:legendary_soul_sniper",30),("gravebound:champion_bone_ballista",11),("gravebound:legendary_bone_ballista",31)):
        assert groups[key]["minecraft:variant"]["value"] == variant
