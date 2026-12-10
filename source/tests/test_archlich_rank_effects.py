"""Archlich Champion and Legendary rank-effect regression checks."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RP = ROOT / "src" / "RP"
BP = ROOT / "src" / "BP"


def test_rank_selectors_cover_specialist_variants():
    desc = json.loads((RP / "entity/archlich.entity.json").read_text())["minecraft:client_entity"]["description"]
    assert {"archlich_champion_mote": "query.is_variant(2) || query.is_variant(16) || query.is_variant(17)"} in desc["scripts"]["animate"]
    assert {"archlich_legendary_crown": "query.is_variant(3) || query.is_variant(36) || query.is_variant(37)"} in desc["scripts"]["animate"]
    assert desc["particle_effects"]["archlich_champion_mote"] == "gravebound:archlich_champion_mote"
    assert desc["particle_effects"]["archlich_legendary_sigil"] == "gravebound:archlich_legendary_sigil"


def test_halo_orb_and_staff_locators_cover_all_meshes():
    for filename, expected in (("archlich.geo.json", 4), ("archlich_evolution.geo.json", 7)):
        geometries = json.loads((RP / "models/entity" / filename).read_text())["minecraft:geometry"]
        assert len(geometries) == expected
        for geometry in geometries:
            bones = {bone["name"]: bone for bone in geometry["bones"]}
            for bone, locator in (("halo", "archlich_halo"), ("orb_top", "archlich_orb"), ("staff", "archlich_staff")):
                assert locator in bones[bone]["locators"]


def test_rank_animations_emit_at_archlich_anchors():
    animations = json.loads((RP / "animations/gravebound.animation.json").read_text())["animations"]
    for key, effect, expected in (
        ("animation.gravebound.archlich.champion_mote", "archlich_champion_mote", {"archlich_orb", "archlich_staff"}),
        ("animation.gravebound.archlich.legendary_crown", "archlich_legendary_sigil", {"archlich_halo", "archlich_orb", "archlich_staff"}),
    ):
        events = list(animations[key]["particle_effects"].values())
        assert {event["locator"] for event in events} == expected
        assert all(event["effect"] == effect for event in events)


def test_particle_ids_and_texture_paths_exist():
    for filename, identifier, texture in (
        ("archlich_champion_mote.particle.json", "gravebound:archlich_champion_mote", "textures/particle/soul_mote"),
        ("archlich_legendary_sigil.particle.json", "gravebound:archlich_legendary_sigil", "textures/particle/grave_sigil"),
    ):
        particle = json.loads((RP / "particles" / filename).read_text())["particle_effect"]
        assert particle["description"]["identifier"] == identifier
        assert particle["description"]["basic_render_parameters"]["texture"] == texture
        assert (RP / (texture + ".png")).is_file()


def test_ranged_archlich_and_rank_values_remain_intact():
    entity = json.loads((BP / "entities/archlich.json").read_text())["minecraft:entity"]
    assert entity["description"]["identifier"] == "gravebound:archlich"
    assert entity["components"]["minecraft:shooter"]["def"] == "minecraft:shulker_bullet"
    assert entity["components"]["minecraft:behavior.ranged_attack"]
    groups = entity["component_groups"]
    for key, variant in (("gravebound:elite", 1), ("gravebound:champion", 2), ("gravebound:legendary", 3),
                         ("gravebound:champion_soul_sniper", 16), ("gravebound:legendary_soul_sniper", 36),
                         ("gravebound:champion_bone_ballista", 17), ("gravebound:legendary_bone_ballista", 37)):
        assert groups[key]["minecraft:variant"]["value"] == variant
