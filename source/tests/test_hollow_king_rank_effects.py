"""Hollow King rank selector, particle animation and geometry locator tests."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RP = ROOT / "src" / "RP"
BP = ROOT / "src" / "BP"


def read(path):
    return json.loads(path.read_text())


def test_champion_and_legendary_selectors_cover_base_and_hexer_doctrines():
    d = read(RP / "entity/hollow_king.entity.json")["minecraft:client_entity"]["description"]
    assert d["animations"]["hollow_king_champion_void"] == "animation.gravebound.hollow_king.champion_void"
    assert d["animations"]["hollow_king_legendary_rift"] == "animation.gravebound.hollow_king.legendary_rift"
    assert {"hollow_king_champion_void": "query.is_variant(2) || query.is_variant(20) || query.is_variant(21)"} in d["scripts"]["animate"]
    assert {"hollow_king_legendary_rift": "query.is_variant(3) || query.is_variant(40) || query.is_variant(41)"} in d["scripts"]["animate"]


def test_all_rank_doctrine_and_evolution_models_have_four_void_anchors():
    names = [
        "hollow_king.geo.json",
        "hollow_king_elite.geo.json",
        "hollow_king_champion.geo.json",
        "hollow_king_legendary.geo.json",
        "hollow_king_champion_harbinger.geo.json",
        "hollow_king_champion_plague_oracle.geo.json",
        "hollow_king_legendary_harbinger.geo.json",
        "hollow_king_legendary_plague_oracle.geo.json",
        "hollow_king_evolution.geo.json",
    ]
    total = placements = 0
    expected = (
        ("void_throne", "hollow_king_core"),
        ("king_mask", "hollow_king_crown"),
        ("broken_crown_l", "hollow_king_rift_left"),
        ("broken_crown_r", "hollow_king_rift_right"),
    )
    for name in names:
        for geometry in read(RP / "models/entity" / name)["minecraft:geometry"]:
            total += 1
            bones = {bone["name"]: bone for bone in geometry["bones"]}
            for bone_name, locator in expected:
                assert locator in bones[bone_name].get("locators", {}), (name, geometry["description"]["identifier"], locator)
                placements += 1
    assert total == 15
    assert placements == 60


def test_rank_particle_animations_use_the_hollow_king_locators():
    animations = read(RP / "animations/gravebound.animation.json")["animations"]
    champion = animations["animation.gravebound.hollow_king.champion_void"]["particle_effects"]
    legendary = animations["animation.gravebound.hollow_king.legendary_rift"]["particle_effects"]
    assert {v["locator"] for v in champion.values()} == {
        "hollow_king_core", "hollow_king_crown", "hollow_king_rift_left", "hollow_king_rift_right"
    }
    assert {v["locator"] for v in legendary.values()} == {
        "hollow_king_core", "hollow_king_crown", "hollow_king_rift_left", "hollow_king_rift_right"
    }
    for name, identifier, texture in (
        ("hollow_king_champion_void.particle.json", "gravebound:hollow_king_champion_void", "void_rift.png"),
        ("hollow_king_legendary_rift.particle.json", "gravebound:hollow_king_legendary_rift", "abyssal_eye.png"),
    ):
        particle = read(RP / "particles" / name)["particle_effect"]
        assert particle["description"]["identifier"] == identifier
        assert (RP / "textures/particle" / texture).is_file()


def test_six_personal_evolution_marks_remain_independent_of_rank_variants():
    entity = read(BP / "entities/hollow_king.json")["minecraft:entity"]
    marks = {
        "gravebound:visual_spectral_ascendant": 1,
        "gravebound:visual_royal_ascendant": 2,
        "gravebound:visual_corrupted_ascendant": 3,
        "gravebound:visual_spectral_exalted": 4,
        "gravebound:visual_royal_exalted": 5,
        "gravebound:visual_corrupted_exalted": 6,
    }
    for group, mark in marks.items():
        assert entity["component_groups"][group]["minecraft:mark_variant"]["value"] == mark
        event = entity["events"][group.replace("visual_", "set_visual_")]
        assert event["add"]["component_groups"] == [group]
