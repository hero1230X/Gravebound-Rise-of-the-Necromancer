"""Plague Hierophant rank-effect regression checks."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RP = ROOT / "src" / "RP"
BP = ROOT / "src" / "BP"


def test_rank_selectors_cover_specialist_variants():
    desc = json.loads((RP / "entity/plague_hierophant.entity.json").read_text())["minecraft:client_entity"]["description"]
    assert {"champion_miasma": "query.is_variant(2) || query.is_variant(16) || query.is_variant(17)"} in desc["scripts"]["animate"]
    assert {"legendary_pestilence": "query.is_variant(3) || query.is_variant(36) || query.is_variant(37)"} in desc["scripts"]["animate"]
    assert desc["particle_effects"]["plague_hierophant_champion_mote"] == "gravebound:plague_hierophant_champion_mote"
    assert desc["particle_effects"]["plague_hierophant_legendary_miasma"] == "gravebound:plague_hierophant_legendary_miasma"


def test_censer_staff_and_halo_locators_cover_all_meshes():
    for filename, expected in (("plague_hierophant.geo.json", 4), ("plague_hierophant_evolution.geo.json", 7)):
        geometries = json.loads((RP / "models/entity" / filename).read_text())["minecraft:geometry"]
        assert len(geometries) == expected
        for geometry in geometries:
            bones = {bone["name"]: bone for bone in geometry["bones"]}
            for bone, locator in (
                ("censer", "plague_hierophant_censer"),
                ("plague_staff", "plague_hierophant_staff"),
                ("halo", "plague_hierophant_halo"),
            ):
                assert locator in bones[bone]["locators"]


def test_rank_animations_emit_at_the_correct_anchors():
    animations = json.loads((RP / "animations/gravebound.animation.json").read_text())["animations"]
    for key, effect, expected in (
        ("animation.gravebound.plague_hierophant.champion_miasma", "plague_hierophant_champion_mote", {"plague_hierophant_censer", "plague_hierophant_staff"}),
        ("animation.gravebound.plague_hierophant.legendary_pestilence", "plague_hierophant_legendary_miasma", {"plague_hierophant_halo", "plague_hierophant_censer", "plague_hierophant_staff"}),
    ):
        events = list(animations[key]["particle_effects"].values())
        assert {event["locator"] for event in events} == expected
        assert all(event["effect"] == effect for event in events)


def test_particle_identifiers_and_existing_texture_paths():
    for filename, identifier, texture in (
        ("plague_hierophant_champion_mote.particle.json", "gravebound:plague_hierophant_champion_mote", "textures/particle/soul_mote"),
        ("plague_hierophant_legendary_miasma.particle.json", "gravebound:plague_hierophant_legendary_miasma", "textures/particle/wraith_flame"),
    ):
        particle = json.loads((RP / "particles" / filename).read_text())["particle_effect"]
        assert particle["description"]["identifier"] == identifier
        assert particle["description"]["basic_render_parameters"]["texture"] == texture
        assert (RP / (texture + ".png")).is_file()


def test_existing_ranged_role_and_rank_values_are_preserved():
    entity = json.loads((BP / "entities/plague_hierophant.json").read_text())["minecraft:entity"]
    assert entity["description"]["identifier"] == "gravebound:plague_hierophant"
    assert entity["components"]["minecraft:shooter"]["def"] == "minecraft:shulker_bullet"
    assert entity["components"]["minecraft:behavior.ranged_attack"]
    groups = entity["component_groups"]
    for key, variant in (("gravebound:elite", 1), ("gravebound:champion", 2), ("gravebound:legendary", 3),
                         ("gravebound:champion_soul_sniper", 16), ("gravebound:legendary_soul_sniper", 36),
                         ("gravebound:champion_bone_ballista", 17), ("gravebound:legendary_bone_ballista", 37)):
        assert groups[key]["minecraft:variant"]["value"] == variant
