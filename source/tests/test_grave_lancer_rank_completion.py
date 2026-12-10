"""Grave Lancer summon, rank, combat, ownership and progression regressions."""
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


def test_grave_lancer_is_a_grimoire_native_rank_three_summon():
    summon = re.search(
        r'\{id:"grave_lancer",name:"Grave Lancer",mana:138,rank:3,ritual:3,'
        r'souls:\{warrior:6,beast:5,arcane:3\}',
        MAIN,
    )
    assert summon
    assert 'const EXOTIC_SUMMONS = new Set(["ashen_revenant","void_revenant","soul_devourer"])' in MAIN
    assert '"gravebound:grave_lancer"' in MAIN


def test_grave_lancer_has_owned_skirmisher_and_beast_soul_identity():
    assert 'if(id==="grave_lancer"||id==="soul_reaver")return "skirmisher";' in MAIN
    assert '"gravebound:grave_lancer"' in MAIN.split(
        "const GRAVEBOUND_OWNABLE_ENTITY_IDS", 1
    )[1].split("]);", 1)[0]
    soul_classifier = extract_function("classifySoul")
    assert 'id.includes("grave_lancer")' in soul_classifier
    assert 'return "beast";' in soul_classifier


def test_grave_lancer_base_rank_and_doctrine_stats_are_consistent():
    entity = read(BP / "entities" / "grave_lancer.json")["minecraft:entity"]
    groups = entity["component_groups"]
    expected = {
        "base": (132, 18, 0.37, 0),
        "gravebound:elite": (169, 21, 0.3848, 1),
        "gravebound:champion": (218, 24, 0.3996, 2),
        "gravebound:legendary": (277, 28, 0.4144, 3),
        "gravebound:champion_veil_stalker": (324, 31, 0.259, 14),
        "gravebound:champion_riftblade": (324, 31, 0.259, 15),
        "gravebound:legendary_veil_stalker": (436, 38, 0.274, 34),
        "gravebound:legendary_riftblade": (436, 38, 0.274, 35),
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


def test_grave_lancer_keeps_owner_follow_and_six_personal_evolution_marks():
    entity = read(BP / "entities" / "grave_lancer.json")["minecraft:entity"]
    groups = entity["component_groups"]
    events = entity["events"]
    assert "gravebound:follow_owner" in groups
    assert "minecraft:behavior.follow_owner" in groups["gravebound:follow_owner"]
    assert "gravebound:enable_follow_owner" in events
    assert "gravebound:disable_follow_owner" in events
    for mark in (
        "spectral_ascendant", "royal_ascendant", "corrupted_ascendant",
        "spectral_exalted", "royal_exalted", "corrupted_exalted",
    ):
        assert f"gravebound:visual_{mark}" in groups
        assert f"gravebound:set_visual_{mark}" in events


def test_grave_lancer_signature_pulse_progresses_from_single_target_to_multi_target():
    normal = extract_function("missingSpeciesPulse")
    ascended_dispatch = extract_function("ascendedSpeciesPulse")
    ascended = extract_function("ascendedMissingSpeciesPulse")
    assert 'if(rank<2)missingSpeciesPulse(entity,id,rank,scale);' in MAIN
    assert 'if(rank>=2)ascendedSpeciesPulse(entity,id,rank,scale);' in MAIN
    assert 'ascendedMissingSpeciesPulse(entity,id,rank,scale);' in ascended_dispatch

    assert 'else if(id==="grave_lancer"){' in normal
    assert 'hostileNear(entity,15)[0]' in normal
    assert 'entity.addEffect("speed",65,{amplifier:2,showParticles:false})' in normal
    assert 'Math.round(9*scale)' in normal
    assert 't.addEffect("slowness",60,{amplifier:0,showParticles:false})' in normal
    assert 'cause:"entityAttack",damagingEntity:entity' in normal

    assert 'else if(id==="grave_lancer"){entity.addEffect("speed",120,{amplifier:legendary?4:3,showParticles:false})' in ascended
    assert 'hostileNear(entity,legendary?24:20).slice(0,legendary?4:2)' in ascended
    assert 'Math.round((legendary?20:16)*scale)' in ascended
    assert 't.addEffect("slowness",130,{amplifier:2,showParticles:false})' in ascended
    assert 'cause:"entityAttack",damagingEntity:entity' in ascended


def test_owned_grave_lancer_kills_feed_the_same_necromancer_progression_path():
    resolver = extract_function("resolveDamageSourceEntity")
    credit = extract_function("buildNecromancerKillCredit")
    grant = extract_function("grantNecromancerKillProgress")
    record = extract_function("recordUnitKill")
    assert "component?.owner?.isValid" in resolver
    assert 'const kind=classifySoul(dead)' in credit
    assert 'addSoul(player,credit.kind,rewardAmount,credit.source,credit.origin,credit.dimension,null,true)' in grant
    assert 'killer.getDynamicProperty("gravebound:owner")' in record
    assert 'grantNecromancerKillProgress(ownerPlayer,credit)' in record
    assert 'queueOfflineNecromancerKillCredit(ownerId,credit)' in record
    assert 'grantUnitExperience(killer,"combat",award)' in record


def test_offline_owned_kill_credit_is_restored_on_owner_spawn():
    assert "function queueOfflineNecromancerKillCredit(owner,credit)" in MAIN
    assert "function applyOfflineNecromancerKillCredits(player)" in MAIN
    assert "applyOfflineNecromancerKillCredits(player);" in MAIN


def test_grave_lancer_client_selector_and_particle_assets_are_resolvable():
    client = read(RP / "entity" / "grave_lancer.entity.json")["minecraft:client_entity"]["description"]
    selectors = client["scripts"]["animate"]
    assert {"champion_spark": "query.variant == 2 || query.variant == 14 || query.variant == 15"} in selectors
    assert {"legendary_wake": "(query.variant == 3 || query.variant == 34 || query.variant == 35) && query.modified_move_speed > 0.02"} in selectors
    assert "grave_lancer_champion_spark" in client["particle_effects"]
    assert "grave_lancer_legendary_wake" in client["particle_effects"]
    assert "controller.render.gravebound_evolution" in client["render_controllers"]


def test_grave_lancer_lance_and_mount_locators_cover_all_rank_and_evolution_meshes():
    for filename, expected in (
        ("grave_lancer.geo.json", 4),
        ("grave_lancer_evolution.geo.json", 7),
    ):
        geometries = read(RP / "models" / "entity" / filename)["minecraft:geometry"]
        assert len(geometries) == expected
        for geometry in geometries:
            bones = {bone["name"]: bone for bone in geometry["bones"]}
            assert bones["lance"]["locators"]["grave_lancer_lance_tip"]["offset"] == [0, 9, -20]
            assert bones["mount_body"]["locators"]["grave_lancer_mount_wake"]["offset"] == [0, 2, 14]
