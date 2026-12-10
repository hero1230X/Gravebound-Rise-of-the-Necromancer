"""Plague Hierophant rank completion and progression regression checks."""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RP = ROOT / "src" / "RP"
BP = ROOT / "src" / "BP"


def test_plague_hierophant_is_a_grimoire_native_owned_hexer():
    main = (BP / "scripts/main.js").read_text()
    summon = '{id:"plague_hierophant",name:"Plague Hierophant",mana:175,rank:3,ritual:3,souls:{arcane:10,void:4,ancient:3}'
    assert summon in main
    ownable = main.split("GRAVEBOUND_OWNABLE_ENTITY_IDS=new Set([", 1)[1].split("]);", 1)[0]
    assert '"gravebound:plague_hierophant"' in ownable
    assert 'id.includes("plague_hierophant")' in main.split("function classifySoul", 1)[1].split("function isHostileEntity", 1)[0]
    assert 'id==="plague_hierophant"||id==="archlich")return "hexer"' in main
    assert "buildNecromancerKillCredit(dead)" in main
    assert "grantNecromancerKillProgress(ownerPlayer,credit)" in main
    assert "queueOfflineNecromancerKillCredit(ownerId,credit)" in main


def test_native_rank_stats_and_hexer_doctrine_stats_match():
    entity = json.loads((BP / "entities/plague_hierophant.json").read_text())["minecraft:entity"]
    expected = {
        "base": (112, 5, 0.23, 0),
        "gravebound:elite": (146, 6, 0.2392, 1),
        "gravebound:champion": (190, 7, 0.2484, 2),
        "gravebound:legendary": (246, 8, 0.2576, 3),
        "gravebound:champion_harbinger": (190, 7, 0.2484, 20),
        "gravebound:champion_plague_oracle": (190, 7, 0.2484, 21),
        "gravebound:legendary_harbinger": (246, 8, 0.2576, 40),
        "gravebound:legendary_plague_oracle": (246, 8, 0.2576, 41),
    }
    for key, (hp, damage, speed, variant) in expected.items():
        block = entity["components"] if key == "base" else entity["component_groups"][key]
        assert block["minecraft:health"]["value"] == hp
        assert block["minecraft:attack"]["damage"] == damage
        assert math.isclose(block["minecraft:movement"]["value"], speed, rel_tol=1e-8)
        if key == "base":
            assert block["minecraft:mark_variant"]["value"] == variant
        else:
            assert block["minecraft:variant"]["value"] == variant


def test_only_valid_hexer_doctrines_can_be_applied():
    entity = json.loads((BP / "entities/plague_hierophant.json").read_text())["minecraft:entity"]
    groups, events = entity["component_groups"], entity["events"]
    names = (
        "gravebound:champion_harbinger", "gravebound:champion_plague_oracle",
        "gravebound:legendary_harbinger", "gravebound:legendary_plague_oracle",
    )
    assert not any("soul_sniper" in key or "bone_ballista" in key for key in groups)
    assert not any("soul_sniper" in key or "bone_ballista" in key for key in events)
    for name in names:
        assert name in groups
        stage, doctrine = name.removeprefix("gravebound:").split("_", 1)
        event = events[f"gravebound:appearance_{stage}_{doctrine}"]
        assert event["add"]["component_groups"] == [name]
        assert set(names).issubset(event["remove"]["component_groups"])
        assert f"gravebound:{stage}" in event["remove"]["component_groups"]
    for key in ("gravebound:set_elite", "gravebound:set_champion", "gravebound:set_legendary"):
        assert set(names).issubset(events[key]["remove"]["component_groups"])


def test_rank_effect_selectors_match_hexer_variants_and_meshes():
    desc = json.loads((RP / "entity/plague_hierophant.entity.json").read_text())["minecraft:client_entity"]["description"]
    assert {"champion_miasma": "query.variant == 2 || query.variant == 20 || query.variant == 21"} in desc["scripts"]["animate"]
    assert {"legendary_pestilence": "query.variant == 3 || query.variant == 40 || query.variant == 41"} in desc["scripts"]["animate"]
    for filename, expected in (("plague_hierophant.geo.json", 4), ("plague_hierophant_evolution.geo.json", 7)):
        geometries = json.loads((RP / "models/entity" / filename).read_text())["minecraft:geometry"]
        assert len(geometries) == expected
        for geometry in geometries:
            bones = {bone["name"]: bone for bone in geometry["bones"]}
            for bone, locator in (("censer", "plague_hierophant_censer"), ("plague_staff", "plague_hierophant_staff"), ("halo", "plague_hierophant_halo")):
                assert locator in bones[bone]["locators"]


def test_rank_particles_and_animation_anchors_are_complete():
    desc = json.loads((RP / "entity/plague_hierophant.entity.json").read_text())["minecraft:client_entity"]["description"]
    assert desc["particle_effects"]["plague_hierophant_champion_mote"] == "gravebound:plague_hierophant_champion_mote"
    assert desc["particle_effects"]["plague_hierophant_legendary_miasma"] == "gravebound:plague_hierophant_legendary_miasma"
    animations = json.loads((RP / "animations/gravebound.animation.json").read_text())["animations"]
    for key, effect, expected in (
        ("animation.gravebound.plague_hierophant.champion_miasma", "plague_hierophant_champion_mote", {"plague_hierophant_censer", "plague_hierophant_staff"}),
        ("animation.gravebound.plague_hierophant.legendary_pestilence", "plague_hierophant_legendary_miasma", {"plague_hierophant_halo", "plague_hierophant_censer", "plague_hierophant_staff"}),
    ):
        events = list(animations[key]["particle_effects"].values())
        assert {event["locator"] for event in events} == expected
        assert all(event["effect"] == effect for event in events)


def test_plague_hierophant_species_pulses_and_shared_owner_progression():
    main = (BP / "scripts/main.js").read_text()
    standard_start = main.index("function ascendedSpeciesPulse")
    standard_end = main.index("function ascendedMissingSpeciesPulse", standard_start)
    standard = main[standard_start:standard_end]
    assert 'id==="plague_hierophant"' in standard
    assert 't.addEffect("poison",95,{amplifier:0,showParticles:false})' in standard
    assert 't.addEffect("weakness",80,{amplifier:0,showParticles:false})' in standard
    assert 't.addEffect("slowness",55,{amplifier:0,showParticles:false})' in standard
    ascended_start = main.index("function ascendedMissingSpeciesPulse")
    ascended_end = main.index("\nfunction ", ascended_start + 1)
    ascended = main[ascended_start:] if ascended_end < 0 else main[ascended_start:ascended_end]
    assert 'id==="plague_hierophant"' in ascended
    assert 'hostileNear(entity,legendary?17:14).slice(0,legendary?8:6)' in ascended
    assert 't.addEffect("poison",legendary?190:145,{amplifier:legendary?1:0,showParticles:false})' in ascended
    assert 't.addEffect("weakness",150,{amplifier:1,showParticles:false})' in ascended
    assert 't.addEffect("slowness",110,{amplifier:1,showParticles:false})' in ascended
    assert "function resolveDamageSourceEntity(source,projectile)" in main
    assert "buildNecromancerKillCredit(dead)" in main
    assert "grantNecromancerKillProgress(ownerPlayer,credit)" in main
    assert "queueOfflineNecromancerKillCredit(ownerId,credit)" in main
