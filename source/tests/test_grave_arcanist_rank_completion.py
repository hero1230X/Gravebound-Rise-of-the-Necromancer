"""Grave Arcanist summon, doctrine, spell-pulse and shared progression regression tests."""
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


def test_grave_arcanist_is_a_grimoire_native_rank_two_summon():
    assert re.search(
        r'\{id:"grave_arcanist",name:"Grave Arcanist",mana:105,rank:2,ritual:2,'
        r'souls:\{arcane:6,raw:2,void:1\}',
        MAIN,
    )
    assert '"gravebound:grave_arcanist"' in MAIN.split(
        "const GRAVEBOUND_OWNABLE_ENTITY_IDS", 1
    )[1].split("]);", 1)[0]
    assert 'const EXOTIC_SUMMONS = new Set(["ashen_revenant","void_revenant","soul_devourer"])' in MAIN


def test_grave_arcanist_is_an_owned_arcane_hexer_with_ranged_attack():
    classifier = extract_function("classifySoul")
    role = extract_function("legionCombatRole")
    entity = read(BP / "entities" / "grave_arcanist.json")["minecraft:entity"]
    assert 'id.includes("grave_arcanist")' in classifier
    assert 'return "arcane";' in classifier
    assert 'if(id==="grave_arcanist")return "hexer";' in role
    assert entity["description"]["identifier"] == "gravebound:grave_arcanist"
    assert entity["components"]["minecraft:type_family"]["family"] == [
        "gravebound", "undead", "gravebound_allied"
    ]
    assert entity["components"]["minecraft:shooter"]["def"] == "minecraft:shulker_bullet"
    assert entity["components"]["minecraft:behavior.ranged_attack"]["attack_radius"] == 22
    assert "gravebound:follow_owner" in entity["component_groups"]
    assert "gravebound:enable_follow_owner" in entity["events"]
    assert "gravebound:disable_follow_owner" in entity["events"]


def test_grave_arcanist_standard_rank_stats_and_growth():
    entity = read(BP / "entities" / "grave_arcanist.json")["minecraft:entity"]
    groups = entity["component_groups"]
    expected = {
        "base": (84, 8, 0.24, 0),
        "gravebound:elite": (108, 10, 0.2496, 1),
        "gravebound:champion": (139, 12, 0.2592, 2),
        "gravebound:legendary": (176, 14, 0.2688, 3),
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


def test_grave_arcanist_doctrine_appearance_matches_hexer_role_and_preserves_rank_stats():
    entity = read(BP / "entities" / "grave_arcanist.json")["minecraft:entity"]
    groups, events = entity["component_groups"], entity["events"]
    expected = {
        "gravebound:champion_harbinger": (139, 12, 0.2592, 20),
        "gravebound:champion_plague_oracle": (139, 12, 0.2592, 21),
        "gravebound:legendary_harbinger": (176, 14, 0.2688, 40),
        "gravebound:legendary_plague_oracle": (176, 14, 0.2688, 41),
    }
    for name, (health, attack, speed, variant) in expected.items():
        group = groups[name]
        assert group["minecraft:health"]["value"] == health
        assert group["minecraft:attack"]["damage"] == attack
        assert math.isclose(
            group["minecraft:movement"]["value"], speed, rel_tol=1e-9, abs_tol=1e-9
        )
        assert group["minecraft:variant"]["value"] == variant
        suffix = name.removeprefix("gravebound:")
        assert f"gravebound:appearance_{suffix}" in events
        event = events[f"gravebound:appearance_{suffix}"]
        assert name in event["add"]["component_groups"]
        for other in expected:
            assert other in event["remove"]["component_groups"]

    assert not any("soul_sniper" in key or "bone_ballista" in key for key in groups)
    assert not any("soul_sniper" in key or "bone_ballista" in key for key in events)
    for key in ("gravebound:set_elite", "gravebound:set_champion", "gravebound:set_legendary"):
        assert set(expected).issubset(set(events[key]["remove"]["component_groups"]))


def test_grave_arcanist_keeps_six_personal_evolution_marks_separate_from_doctrine():
    entity = read(BP / "entities" / "grave_arcanist.json")["minecraft:entity"]
    groups, events = entity["component_groups"], entity["events"]
    for mark in (
        "spectral_ascendant", "royal_ascendant", "corrupted_ascendant",
        "spectral_exalted", "royal_exalted", "corrupted_exalted",
    ):
        assert f"gravebound:visual_{mark}" in groups
        assert f"gravebound:set_visual_{mark}" in events
    assert "minecraft:mark_variant" in groups["gravebound:visual_spectral_ascendant"]
    assert "minecraft:variant" in groups["gravebound:champion_harbinger"]


def test_grave_arcanist_normal_and_ascended_spell_pulses_scale_by_rank():
    normal = extract_function("missingSpeciesPulse")
    ascended = extract_function("ascendedMissingSpeciesPulse")
    ascended_dispatch = extract_function("ascendedSpeciesPulse")
    assert "missingSpeciesPulse(entity,id,rank,scale)" in MAIN
    assert "ascendedSpeciesPulse(entity,id,rank,scale)" in MAIN
    assert "ascendedMissingSpeciesPulse(entity,id,rank,scale)" in ascended_dispatch

    assert 'else if(id==="grave_arcanist"){' in normal
    assert "hostileNear(entity,22).slice(0,2)" in normal
    assert 'Math.round(6*scale)' in normal
    assert 't.addEffect("weakness",65,{amplifier:0,showParticles:false})' in normal
    assert 'cause:"magic",damagingEntity:entity' in normal

    assert 'if(id==="grave_arcanist"){const foes=hostileNear(entity,legendary?28:22).slice(0,legendary?5:3)' in ascended
    assert 'Math.round((legendary?15:11)*scale)' in ascended
    assert 't.addEffect("weakness",legendary?140:100,{amplifier:1,showParticles:false})' in ascended
    assert 'cause:"magic",damagingEntity:entity' in ascended


def test_player_and_owned_arcanist_kills_share_necromancer_soul_credit():
    resolver = extract_function("resolveDamageSourceEntity")
    grant = extract_function("grantNecromancerKillProgress")
    record = extract_function("recordUnitKill")
    assert "component?.owner?.isValid" in resolver
    assert "function buildNecromancerKillCredit(dead)" in MAIN
    assert "const kind=classifySoul(dead);" in extract_function("buildNecromancerKillCredit")
    assert 'addSoul(player,credit.kind,rewardAmount,credit.source,credit.origin,credit.dimension,null,true)' in grant
    assert 'killer.getDynamicProperty("gravebound:owner")' in record
    assert "grantNecromancerKillProgress(ownerPlayer,credit)" in record
    assert "queueOfflineNecromancerKillCredit(ownerId,credit)" in record
    assert "applyOfflineNecromancerKillCredits(player);" in MAIN


def test_grave_arcanist_rank_visuals_are_gated_to_hexer_doctrine_variants():
    client = read(RP / "entity" / "grave_arcanist.entity.json")["minecraft:client_entity"]["description"]
    selectors = client["scripts"]["animate"]
    assert {"champion_mote": "query.variant == 2 || query.variant == 20 || query.variant == 21"} in selectors
    assert {"legendary_sigil": "query.variant == 3 || query.variant == 40 || query.variant == 41"} in selectors
    assert client["geometry"]["champion_harbinger"] == "geometry.gravebound.grave_arcanist_champion"
    assert client["geometry"]["champion_plague_oracle"] == "geometry.gravebound.grave_arcanist_champion"
    assert client["geometry"]["legendary_harbinger"] == "geometry.gravebound.grave_arcanist_legendary"
    assert client["geometry"]["legendary_plague_oracle"] == "geometry.gravebound.grave_arcanist_legendary"
    assert "grave_arcanist_champion_mote" in client["particle_effects"]
    assert "grave_arcanist_legendary_sigil" in client["particle_effects"]


def test_hexer_doctrine_variant_indices_resolve_to_expected_render_controller_slots():
    controller = read(RP / "render_controllers" / "gravebound.render_controllers.json")["render_controllers"]["controller.render.gravebound"]
    geometries = controller["arrays"]["geometries"]["Array.gravebound_models"]
    assert geometries[20] == "Geometry.champion_harbinger"
    assert geometries[21] == "Geometry.champion_plague_oracle"
    assert geometries[40] == "Geometry.legendary_harbinger"
    assert geometries[41] == "Geometry.legendary_plague_oracle"


def test_grave_arcanist_visuals_keep_four_rank_and_seven_evolution_mesh_locators():
    for filename, expected in (
        ("grave_arcanist.geo.json", 4),
        ("grave_arcanist_evolution.geo.json", 7),
    ):
        geometries = read(RP / "models" / "entity" / filename)["minecraft:geometry"]
        assert len(geometries) == expected
        for geometry in geometries:
            bones = {bone["name"]: bone for bone in geometry["bones"]}
            assert "grave_arcanist_core" in bones["soul_core"]["locators"]
            assert "grave_arcanist_sigil" in bones["sigil"]["locators"]
