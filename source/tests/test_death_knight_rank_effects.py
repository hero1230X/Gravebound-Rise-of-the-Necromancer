"""Death Knight Champion/Legendary rank aura integration regression tests."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RP = ROOT / "src" / "RP"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_death_knight_rank_aura_selectors_use_supported_variant_queries():
    description = read(RP / "entity/death_knight.entity.json")["minecraft:client_entity"]["description"]
    assert description["animations"]["champion_aura"] == "animation.gravebound.death_knight.champion_aura"
    assert description["animations"]["legendary_aura"] == "animation.gravebound.death_knight.legendary_aura"
    assert {"champion_aura": "query.variant == 2 || query.variant == 10 || query.variant == 11"} in description["scripts"]["animate"]
    assert {"legendary_aura": "query.variant == 3 || query.variant == 30 || query.variant == 31"} in description["scripts"]["animate"]


def test_every_death_knight_rank_doctrine_and_evolution_mesh_has_both_aura_locators():
    names = (
        "death_knight.geo.json",
        "death_knight_elite.geo.json",
        "death_knight_champion.geo.json",
        "death_knight_legendary.geo.json",
        "death_knight_champion_ravager.geo.json",
        "death_knight_champion_oathbreaker.geo.json",
        "death_knight_legendary_ravager.geo.json",
        "death_knight_legendary_oathbreaker.geo.json",
        "death_knight_evolution.geo.json",
    )
    total = 0
    for name in names:
        for geometry in read(RP / "models/entity" / name)["minecraft:geometry"]:
            total += 1
            bones = {bone["name"]: bone for bone in geometry["bones"]}
            for bone_name, locator_name in (
                ("executioner_mask", "death_knight_crown"),
                ("scythe_arm", "death_knight_scythe"),
            ):
                bone = bones[bone_name]
                locator = bone["locators"][locator_name]
                assert bone["rotation"] == [0, 0, 0]
                assert locator["offset"] == [0, 0, 0]
                assert locator["rotation"] == [0, 0, 0]
    assert total == 15


def test_death_knight_rank_aura_animations_reference_registered_particles_and_locators():
    description = read(RP / "entity/death_knight.entity.json")["minecraft:client_entity"]["description"]
    animations = read(RP / "animations/gravebound.animation.json")["animations"]
    bindings = (
        ("champion_aura", "animation.gravebound.death_knight.champion_aura",
         "death_knight_champion_mote", "death_knight_crown"),
        ("legendary_aura", "animation.gravebound.death_knight.legendary_aura",
         "death_knight_legendary_flame", "death_knight_scythe"),
    )
    for alias, animation_id, particle_id, locator in bindings:
        events = animations[animation_id]["particle_effects"].values()
        assert events
        assert {event["effect"] for event in events} == {particle_id}
        assert {event["locator"] for event in events} == {locator}
        assert description["particle_effects"][particle_id] == f"gravebound:{particle_id}"
        animation = animations[animation_id]
        assert animation["bones"] and "root" in animation["bones"]


def test_death_knight_rank_particle_definitions_resolve_their_textures():
    for name, identifier, texture in (
        ("death_knight_champion_mote.particle.json", "gravebound:death_knight_champion_mote", "soul_mote.png"),
        ("death_knight_legendary_flame.particle.json", "gravebound:death_knight_legendary_flame", "wraith_flame.png"),
    ):
        particle = read(RP / "particles" / name)["particle_effect"]
        assert particle["description"]["identifier"] == identifier
        assert (RP / "textures/particle" / texture).is_file()
