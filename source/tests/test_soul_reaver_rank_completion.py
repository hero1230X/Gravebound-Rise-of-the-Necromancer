"""Soul Reaver summon, skirmisher doctrines, rank pulse, and owner progression tests."""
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
    end = MAIN.find("\\nfunction ", start + 1)
    return MAIN[start:] if end < 0 else MAIN[start:end]


def test_soul_reaver_is_a_rank_three_grimoire_summon():
    assert re.search(
        r'\\{id:"soul_reaver",name:"Soul Reaver",mana:165,rank:3,ritual:3,'
        r'souls:\\{warrior:8,beast:6,ancient:4,void:2\\}',
        MAIN,
    )
    ownable = MAIN.split("const GRAVEBOUND_OWNABLE_ENTITY_IDS", 1)[1].split("]);", 1)[0]
    assert '"gravebound:soul_reaver"' in ownable
    assert 'const EXOTIC_SUMMONS = new Set(["ashen_revenant","void_revenant","soul_devourer"])' in MAIN


def test_soul_reaver_is_warrior_classified_and_skirmisher_role():
    classifier = extract_function("classifySoul")
    role = extract_function("legionCombatRole")
    assert 'id.includes("soul_reaver")' in classifier
    assert 'return "warrior";' in classifier
    assert 'id==="grave_lancer"||id==="soul_reaver")return "skirmisher"' in role


def test_soul_reaver_is_owned_followable_mounted_melee_undead():
    entity = read(BP / "entities" / "soul_reaver.json")["minecraft:entity"]
    components = entity["components"]
    assert entity["description"]["identifier"] == "gravebound:soul_reaver"
    assert components["minecraft:type_family"]["family"] == ["gravebound", "undead", "gravebound_allied"]
    assert components["minecraft:attack"]["damage"] == 24
    assert components["minecraft:behavior.melee_attack"]["priority"] == 3
    assert components["minecraft:navigation.walk"]
    assert "gravebound:follow_owner" in entity["component_groups"]
    assert "gravebound:enable_follow_owner" in entity["events"]
    assert "gravebound:disable_follow_owner" in entity["events"]


def test_soul_reaver_base_and_rank_stats_remain_intact():
    entity = read(BP / "entities" / "soul_reaver.json")["minecraft:entity"]
    expected = {
        "base": (178, 24, 0.335, 0),
        "gravebound:elite": (231, 28, 0.3484, 1),
        "gravebound:champion": (303, 32, 0.3618, 2),
        "gravebound:legendary": (392, 40, 0.3752, 3),
    }
    for key, (hp, damage, speed, variant) in expected.items():
        block = entity["components"] if key == "base" else entity["component_groups"][key]
        assert block["minecraft:health"]["value"] == hp
        assert block["minecraft:attack"]["damage"] == damage
        assert math.isclose(block["minecraft:movement"]["value"], speed, rel_tol=1e-8)
        marker = block.get("minecraft:variant", block.get("minecraft:mark_variant"))
        assert marker["value"] == variant


def test_soul_reaver_doctrine_groups_match_skirmisher_role_and_preserve_rank_power():
    entity = read(BP / "entities" / "soul_reaver.json")["minecraft:entity"]
    groups, events = entity["component_groups"], entity["events"]
    expected = {
        "gravebound:champion_veil_stalker": (303, 32, 0.3618, 14),
        "gravebound:champion_riftblade": (303, 32, 0.3618, 15),
        "gravebound:legendary_veil_stalker": (392, 40, 0.3752, 34),
        "gravebound:legendary_riftblade": (392, 40, 0.3752, 35),
    }
    for name, (hp, damage, speed, variant) in expected.items():
        group = groups[name]
        assert group["minecraft:health"]["value"] == hp
        assert group["minecraft:attack"]["damage"] == damage
        assert math.isclose(group["minecraft:movement"]["value"], speed, rel_tol=1e-8)
        assert group["minecraft:variant"]["value"] == variant
        event_name = "gravebound:appearance_" + name.removeprefix("gravebound:")
        assert event_name in events
        assert name in events[event_name]["add"]["component_groups"]
        assert set(expected).issubset(events[event_name]["remove"]["component_groups"])
    assert not any("ravager" in key or "oathbreaker" in key for key in groups)
    assert not any("ravager" in key or "oathbreaker" in key for key in events)
    for key in ("gravebound:set_elite", "gravebound:set_champion", "gravebound:set_legendary"):
        assert set(expected).issubset(events[key]["remove"]["component_groups"])


def test_soul_reaver_personal_evolution_marks_remain_independent():
    entity = read(BP / "entities" / "soul_reaver.json")["minecraft:entity"]
    groups, events = entity["component_groups"], entity["events"]
    for mark in ("spectral_ascendant", "royal_ascendant", "corrupted_ascendant",
                 "spectral_exalted", "royal_exalted", "corrupted_exalted"):
        assert f"gravebound:visual_{mark}" in groups
        assert f"gravebound:set_visual_{mark}" in events


def test_soul_reaver_rank_pulses_hunt_lowest_health_ratio_and_restore_vitality():
    ascended = extract_function("ascendedMissingSpeciesPulse")
    standard = extract_function("ascendedSpeciesPulse")
    assert "if(rank>=2)ascendedSpeciesPulse(entity,id,rank,scale);" in MAIN
    assert 'else if(id==="soul_reaver")' in standard
    assert 'hostileNear(entity,12).sort((a,b)=>legionHealthRatio(a)-legionHealthRatio(b))[0]' in standard
    assert 'prey.applyDamage(Math.round(11*scale),{cause:"entityAttack",damagingEntity:entity})' in standard
    assert 'entity.addEffect("regeneration",60,{amplifier:0,showParticles:false})' in standard
    assert 'else if(id==="soul_reaver")' in ascended
    assert "hostileNear(entity,legendary?18:14).sort((a,b)=>legionHealthRatio(a)-legionHealthRatio(b))[0]" in ascended
    assert 'entity.addEffect("speed",120,{amplifier:legendary?3:2,showParticles:false})' in ascended
    assert 'entity.addEffect("regeneration",legendary?120:90,{amplifier:legendary?2:1,showParticles:false})' in ascended


def test_soul_reaver_kills_award_owner_warrior_souls_and_offline_credit():
    assert "function resolveDamageSourceEntity(source)" in MAIN
    resolver = extract_function("resolveDamageSourceEntity")
    classifier = extract_function("classifySoul")
    record = extract_function("recordUnitKill")
    assert "projectile?.owner" in resolver
    assert 'id.includes("soul_reaver")' in classifier
    assert 'return "warrior";' in classifier
    assert "buildNecromancerKillCredit(dead)" in record
    assert "grantNecromancerKillProgress(ownerPlayer,credit)" in record
    assert "queueOfflineNecromancerKillCredit(ownerId,credit)" in record
    assert 'killer.getDynamicProperty("gravebound:owner")' in record


def test_soul_reaver_rank_effects_cover_native_and_skirmisher_doctrine_variants():
    client = read(RP / "entity" / "soul_reaver.entity.json")["minecraft:client_entity"]["description"]
    selectors = client["scripts"]["animate"]
    assert {"champion_reaping": "query.is_variant(2) || query.is_variant(14) || query.is_variant(15)"} in selectors
    assert {"legendary_harvest": "query.is_variant(3) || query.is_variant(34) || query.is_variant(35)"} in selectors
    for key in ("champion_veil_stalker", "champion_riftblade", "legendary_veil_stalker", "legendary_riftblade"):
        assert key in client["geometry"]
    controller = read(RP / "render_controllers" / "gravebound.render_controllers.json")["render_controllers"]["controller.render.gravebound"]
    geometries = controller["arrays"]["geometries"]["Array.gravebound_models"]
    assert geometries[14] == "Geometry.champion_veil_stalker"
    assert geometries[15] == "Geometry.champion_riftblade"
    assert geometries[34] == "Geometry.legendary_veil_stalker"
    assert geometries[35] == "Geometry.legendary_riftblade"


def test_soul_reaver_reaping_and_harvest_particles_cover_all_eleven_meshes():
    for filename, count in (("soul_reaver.geo.json", 4), ("soul_reaver_evolution.geo.json", 7)):
        geometries = read(RP / "models" / "entity" / filename)["minecraft:geometry"]
        assert len(geometries) == count
        for geometry in geometries:
            bones = {bone["name"]: bone for bone in geometry["bones"]}
            assert "soul_reaver_reliquary" in bones["soul_reliquary"]["locators"]
            assert "soul_reaver_scythe" in bones["scythe"]["locators"]
    animations = read(RP / "animations" / "gravebound.animation.json")["animations"]
    for key, effect, count in (
        ("animation.gravebound.soul_reaver.champion_reaping", "soul_reaver_champion_mote", 3),
        ("animation.gravebound.soul_reaver.legendary_harvest", "soul_reaver_legendary_flame", 4),
    ):
        events = list(animations[key]["particle_effects"].values())
        assert len(events) == count
        assert {event["effect"] for event in events} == {effect}
        assert {event["locator"] for event in events} == {"soul_reaver_reliquary", "soul_reaver_scythe"}
