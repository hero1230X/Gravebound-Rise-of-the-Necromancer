"""Soul Colossus rank, ownership, signature pulse and visual regression checks."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BP = ROOT / "src" / "BP"
RP = ROOT / "src" / "RP"

def read(path):
    return json.loads(path.read_text())

def test_grimemore_summon_and_owned_bulwark_registration():
    source = (BP / "scripts" / "main.js").read_text()
    assert re.search(r'id:"soul_colossus",name:"Soul Colossus",mana:225,rank:4,ritual:4,souls:\{ancient:10,void:7,sovereign:3\}', source)
    assert '"gravebound:soul_colossus"' in source
    assert '["crypt_guardian","soul_colossus","crypt_king","ashen_revenant"].includes(id)' in source
    assert 'id.includes("soul_colossus"))return "ancient"' in source

def test_rank_stats_and_doctrine_variants():
    entity = read(BP / "entities" / "soul_colossus.json")["minecraft:entity"]
    groups = entity["component_groups"]
    expected = {
        "gravebound:elite": (497, 35, 0.187, 1),
        "gravebound:champion": (655, 43, 0.194, 2),
        "gravebound:legendary": (882, 53, 0.205, 3),
        "gravebound:champion_bastion": (655, 43, 0.194, 12),
        "gravebound:legendary_bastion": (882, 53, 0.205, 32),
        "gravebound:champion_grave_sentinel": (655, 43, 0.194, 13),
        "gravebound:legendary_grave_sentinel": (882, 53, 0.205, 33),
    }
    for name, (health, attack, speed, variant) in expected.items():
        group = groups[name]
        assert group["minecraft:health"]["value"] == health
        assert group["minecraft:attack"]["damage"] == attack
        assert group["minecraft:movement"]["value"] == speed
        assert group["minecraft:variant"]["value"] == variant
    assert entity["components"]["minecraft:type_family"]["family"] == ["gravebound", "undead", "gravebound_allied"]

def test_ground_shattering_pulse_is_rank_scaled():
    source = (BP / "scripts" / "main.js").read_text()
    assert 'else if(id==="soul_colossus")' in source
    assert 'hostileNear(entity,6.5)' in source
    assert 't.applyDamage(Math.round(18*scale)' in source
    assert 't.addEffect("slowness",70' in source
    assert 'hostileNear(entity,legendary?9:7)' in source
    assert 'if(legendary)t.addEffect("weakness",90' in source

def test_rank_particle_selectors_and_animations():
    desc = read(RP / "entity" / "soul_colossus.entity.json")["minecraft:client_entity"]["description"]
    selectors = desc["scripts"]["animate"]
    assert {"champion_sigil": "query.is_variant(2) || query.is_variant(12) || query.is_variant(13)"} in selectors
    assert {"legendary_gravity": "query.is_variant(3) || query.is_variant(32) || query.is_variant(33)"} in selectors
    assert desc["animations"]["champion_sigil"] == "animation.gravebound.soul_colossus.champion_sigil"
    assert desc["animations"]["legendary_gravity"] == "animation.gravebound.soul_colossus.legendary_gravity"
    animations = read(RP / "animations" / "gravebound.animation.json")["animations"]
    assert {v["locator"] for v in animations["animation.gravebound.soul_colossus.champion_sigil"]["particle_effects"].values()} == {"colossus_rune_core"}
    assert {v["locator"] for v in animations["animation.gravebound.soul_colossus.legendary_gravity"]["particle_effects"].values()} == {"colossus_rune_core", "colossus_crown"}

def test_all_rank_geometry_has_particle_anchors():
    names = [
        "soul_colossus.geo.json", "soul_colossus_elite.geo.json",
        "soul_colossus_champion.geo.json", "soul_colossus_legendary.geo.json",
        "soul_colossus_champion_bastion.geo.json", "soul_colossus_champion_grave_sentinel.geo.json",
        "soul_colossus_legendary_bastion.geo.json", "soul_colossus_legendary_grave_sentinel.geo.json",
    ]
    assert len(names) == 8
    for name in names:
        geometries = read(RP / "models" / "entity" / name)["minecraft:geometry"]
        for geometry in geometries:
            locators = {key for bone in geometry["bones"] for key in bone.get("locators", {})}
            assert {"colossus_rune_core", "colossus_crown"} <= locators, name

def test_particle_definitions_exist():
    expected = {
        "soul_colossus_champion_sigil.particle.json": "gravebound:soul_colossus_champion_sigil",
        "soul_colossus_legendary_gravity.particle.json": "gravebound:soul_colossus_legendary_gravity",
    }
    for name, identifier in expected.items():
        particle = read(RP / "particles" / name)["particle_effect"]
        assert particle["description"]["identifier"] == identifier
