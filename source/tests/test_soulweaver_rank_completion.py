"""Soulweaver summon, support pulse, doctrine, and progression regression tests."""
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BP = ROOT / "src" / "BP"
RP = ROOT / "src" / "RP"
MAIN = (BP / "scripts" / "main.js").read_text(encoding="utf-8")


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def extract_function(name):
    start = MAIN.index(f"function {name}(")
    end = MAIN.find("\nfunction ", start + 1)
    return MAIN[start:] if end < 0 else MAIN[start:end]


def test_soulweaver_is_a_grimoire_native_rank_three_support_summon():
    assert re.search(
        r'\{id:"soulweaver",name:"Soulweaver",mana:136,rank:3,ritual:3,'
        r'souls:\{arcane:7,ancient:3,refined:1\}',
        MAIN,
    )
    assert '"gravebound:soulweaver"' in MAIN.split(
        "const GRAVEBOUND_OWNABLE_ENTITY_IDS", 1
    )[1].split("]);", 1)[0]
    assert 'const EXOTIC_SUMMONS = new Set(["ashen_revenant","void_revenant","soul_devourer"])' in MAIN


def test_soulweaver_is_an_owned_arcane_support_unit_with_flight_and_follow():
    classifier = extract_function("classifySoul")
    role = extract_function("legionCombatRole")
    entity = read(BP / "entities" / "soulweaver.json")["minecraft:entity"]
    assert 'id.includes("soulweaver")' in classifier
    assert 'return "arcane";' in classifier
    assert 'if(id==="soulweaver")return "support";' in role
    assert entity["description"]["identifier"] == "gravebound:soulweaver"
    assert entity["components"]["minecraft:type_family"]["family"] == [
        "gravebound", "undead", "gravebound_allied"
    ]
    assert "minecraft:can_fly" in entity["components"]
    assert "minecraft:navigation.fly" in entity["components"]
    assert "gravebound:follow_owner" in entity["component_groups"]
    assert "gravebound:enable_follow_owner" in entity["events"]
    assert "gravebound:disable_follow_owner" in entity["events"]


def test_soulweaver_base_and_rank_stats_are_consistent():
    entity = read(BP / "entities" / "soulweaver.json")["minecraft:entity"]
    groups = entity["component_groups"]
    expected = {
        "base": (96, 2, 0.25, 0),
        "gravebound:elite": (123, 3, 0.26, 1),
        "gravebound:champion": (158, 4, 0.27, 2),
        "gravebound:legendary": (202, 5, 0.28, 3),
    }
    for key, (health, attack, speed, variant) in expected.items():
        block = entity["components"] if key == "base" else groups[key]
        assert block["minecraft:health"]["value"] == health
        assert block["minecraft:attack"]["damage"] == attack
        assert math.isclose(
            block["minecraft:movement"]["value"], speed, rel_tol=1e-9, abs_tol=1e-9
        )
        marker = block.get("minecraft:variant", block.get("minecraft:mark_variant"))
        assert marker["value"] == variant


def test_soulweaver_doctrine_forms_match_support_role_and_preserve_rank_stats():
    entity = read(BP / "entities" / "soulweaver.json")["minecraft:entity"]
    groups, events = entity["component_groups"], entity["events"]
    expected = {
        "gravebound:champion_grave_cantor": (158, 4, 0.27, 18),
        "gravebound:champion_soul_shepherd": (158, 4, 0.27, 19),
        "gravebound:legendary_grave_cantor": (202, 5, 0.28, 38),
        "gravebound:legendary_soul_shepherd": (202, 5, 0.28, 39),
    }
    for name, (health, attack, speed, variant) in expected.items():
        group = groups[name]
        assert group["minecraft:health"]["value"] == health
        assert group["minecraft:attack"]["damage"] == attack
        assert math.isclose(
            group["minecraft:movement"]["value"], speed, rel_tol=1e-9, abs_tol=1e-9
        )
        assert group["minecraft:variant"]["value"] == variant
        event_name = "gravebound:appearance_" + name.removeprefix("gravebound:")
        assert event_name in events
        event = events[event_name]
        assert name in event["add"]["component_groups"]
        assert set(expected).issubset(set(event["remove"]["component_groups"]))

    assert not any("ravager" in key or "oathbreaker" in key for key in groups)
    assert not any("ravager" in key or "oathbreaker" in key for key in events)
    for key in ("gravebound:set_elite", "gravebound:set_champion", "gravebound:set_legendary"):
        assert set(expected).issubset(set(events[key]["remove"]["component_groups"]))


def test_soulweaver_personal_evolution_marks_remain_separate_from_doctrine_variants():
    entity = read(BP / "entities" / "soulweaver.json")["minecraft:entity"]
    groups, events = entity["component_groups"], entity["events"]
    for mark in (
        "spectral_ascendant", "royal_ascendant", "corrupted_ascendant",
        "spectral_exalted", "royal_exalted", "corrupted_exalted",
    ):
        assert f"gravebound:visual_{mark}" in groups
        assert f"gravebound:set_visual_{mark}" in events
    assert "minecraft:mark_variant" in groups["gravebound:visual_spectral_ascendant"]
    assert "minecraft:variant" in groups["gravebound:champion_grave_cantor"]


def test_soulweaver_champion_and_legendary_support_pulses_scale_to_nearby_allies():
    ascended = extract_function("ascendedMissingSpeciesPulse")
    dispatch = extract_function("ascendedSpeciesPulse")
    assert 'if(rank>=2)ascendedSpeciesPulse(entity,id,rank,scale);' in MAIN
    assert "ascendedMissingSpeciesPulse(entity,id,rank,scale);" in dispatch
    assert 'else if(id==="soulweaver"){' in ascended
    assert "alliesNear(entity,legendary?16:13)" in ascended
    assert 'a.addEffect("regeneration",legendary?180:130,{amplifier:legendary?2:1,showParticles:false})' in ascended
    assert 'a.addEffect("resistance",legendary?130:100,{amplifier:1,showParticles:false})' in ascended
    assert 'a.addEffect("absorption",legendary?120:85,{amplifier:1,showParticles:false})' in ascended


def test_owned_soulweaver_kills_share_necromancer_arcane_soul_credit():
    resolver = extract_function("resolveDamageSourceEntity")
    grant = extract_function("grantNecromancerKillProgress")
    record = extract_function("recordUnitKill")
    assert "component?.owner?.isValid" in resolver
    assert 'id.includes("soulweaver")' in extract_function("classifySoul")
    assert 'return "arcane";' in extract_function("classifySoul")
    assert 'addSoul(player,credit.kind,rewardAmount,credit.source,credit.origin,credit.dimension,null,true)' in grant
    assert 'killer.getDynamicProperty("gravebound:owner")' in record
    assert "grantNecromancerKillProgress(ownerPlayer,credit)" in record
    assert "queueOfflineNecromancerKillCredit(ownerId,credit)" in record
    assert "applyOfflineNecromancerKillCredits(player);" in MAIN


def test_soulweaver_rank_effect_selectors_cover_support_doctrine_variants():
    client = read(RP / "entity" / "soulweaver.entity.json")["minecraft:client_entity"]["description"]
    selectors = client["scripts"]["animate"]
    assert {"champion_mote": "query.variant == 2 || query.variant == 18 || query.variant == 19"} in selectors
    assert {"legendary_halo": "query.variant == 3 || query.variant == 38 || query.variant == 39"} in selectors
    for name in (
        "champion_grave_cantor", "champion_soul_shepherd",
        "legendary_grave_cantor", "legendary_soul_shepherd",
    ):
        assert client["geometry"][name].startswith("geometry.gravebound.soulweaver_")
    assert "soulweaver_champion_mote" in client["particle_effects"]
    assert "soulweaver_legendary_halo" in client["particle_effects"]


def test_support_doctrine_variant_indices_resolve_to_grave_cantor_and_soul_shepherd_slots():
    controller = read(RP / "render_controllers" / "gravebound.render_controllers.json")["render_controllers"]["controller.render.gravebound"]
    geometries = controller["arrays"]["geometries"]["Array.gravebound_models"]
    assert geometries[18] == "Geometry.champion_grave_cantor"
    assert geometries[19] == "Geometry.champion_soul_shepherd"
    assert geometries[38] == "Geometry.legendary_grave_cantor"
    assert geometries[39] == "Geometry.legendary_soul_shepherd"


def test_soulweaver_core_and_halo_locators_cover_all_rank_and_evolution_meshes():
    for filename, expected in (
        ("soulweaver.geo.json", 4),
        ("soulweaver_evolution.geo.json", 7),
    ):
        geometries = read(RP / "models" / "entity" / filename)["minecraft:geometry"]
        assert len(geometries) == expected
        for geometry in geometries:
            bones = {bone["name"]: bone for bone in geometry["bones"]}
            assert "soulweaver_core" in bones["core"]["locators"]
            assert "soulweaver_halo" in bones["halo"]["locators"]
