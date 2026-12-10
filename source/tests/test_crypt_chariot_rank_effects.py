"""Crypt Chariot rank-effect regression checks."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RP = ROOT / "src" / "RP"
BP = ROOT / "src" / "BP"


def test_rank_selectors_and_particle_bindings_cover_doctrines():
    desc = json.loads((RP / "entity/crypt_chariot.entity.json").read_text())["minecraft:client_entity"]["description"]
    assert {"champion_siege_charge": "query.variant == 2 || query.variant == 16 || query.variant == 17"} in desc["scripts"]["animate"]
    assert {"legendary_gravewake": "query.variant == 3 || query.variant == 36 || query.variant == 37"} in desc["scripts"]["animate"]
    assert desc["particle_effects"]["crypt_chariot_champion_sigil"] == "gravebound:crypt_chariot_champion_sigil"
    assert desc["particle_effects"]["crypt_chariot_legendary_wake"] == "gravebound:crypt_chariot_legendary_wake"


def test_sigil_launcher_and_wheel_locators_cover_all_meshes():
    specs = (("crypt_chariot.geo.json", 4), ("crypt_chariot_evolution.geo.json", 7))
    for filename, expected in specs:
        geometries = json.loads((RP / "models/entity" / filename).read_text())["minecraft:geometry"]
        assert len(geometries) == expected
        for geometry in geometries:
            bones = {bone["name"]: bone for bone in geometry["bones"]}
            for bone, locator in (
                ("sigil", "crypt_chariot_sigil"),
                ("launcher_arm", "crypt_chariot_muzzle"),
                ("wheel_l", "crypt_chariot_wheel_left"),
                ("wheel_r", "crypt_chariot_wheel_right"),
            ):
                assert locator in bones[bone]["locators"]


def test_rank_animation_events_use_the_correct_chariot_anchors():
    animations = json.loads((RP / "animations/gravebound.animation.json").read_text())["animations"]
    for key, effect, expected in (
        ("animation.gravebound.crypt_chariot.champion_siege_charge", "crypt_chariot_champion_sigil", {"crypt_chariot_sigil", "crypt_chariot_muzzle"}),
        ("animation.gravebound.crypt_chariot.legendary_gravewake", "crypt_chariot_legendary_wake", {"crypt_chariot_sigil", "crypt_chariot_muzzle", "crypt_chariot_wheel_left", "crypt_chariot_wheel_right"}),
    ):
        events = list(animations[key]["particle_effects"].values())
        assert {event["locator"] for event in events} == expected
        assert all(event["effect"] == effect for event in events)


def test_particle_ids_and_texture_paths_exist():
    for filename, identifier, texture in (
        ("crypt_chariot_champion_sigil.particle.json", "gravebound:crypt_chariot_champion_sigil", "textures/particle/soul_mote"),
        ("crypt_chariot_legendary_wake.particle.json", "gravebound:crypt_chariot_legendary_wake", "textures/particle/wraith_flame"),
    ):
        particle = json.loads((RP / "particles" / filename).read_text())["particle_effect"]
        assert particle["description"]["identifier"] == identifier
        assert particle["description"]["basic_render_parameters"]["texture"] == texture
        assert (RP / (texture + ".png")).is_file()


def test_existing_siege_role_and_rank_values_are_preserved():
    entity = json.loads((BP / "entities/crypt_chariot.json").read_text())["minecraft:entity"]
    assert entity["description"]["identifier"] == "gravebound:crypt_chariot"
    assert entity["components"]["minecraft:shooter"]["def"] == "minecraft:shulker_bullet"
    assert entity["components"]["minecraft:behavior.ranged_attack"]["priority"] == 3
    assert entity["components"]["minecraft:collision_box"]["width"] == 3.4
    groups = entity["component_groups"]
    for key, variant in (("gravebound:elite",1),("gravebound:champion",2),("gravebound:legendary",3),("gravebound:champion_soul_sniper",16),("gravebound:legendary_soul_sniper",36),("gravebound:champion_bone_ballista",17),("gravebound:legendary_bone_ballista",37)):
        assert groups[key]["minecraft:variant"]["value"] == variant



def test_crypt_chariot_is_a_grimoire_native_owned_artillery_unit():
    main = (BP / "scripts/main.js").read_text()
    assert '{id:"crypt_chariot",name:"Crypt Chariot",mana:210,rank:4,ritual:4,souls:{warrior:9,ancient:8,beast:7,refined:2}' in main
    assert '"gravebound:crypt_chariot"' in main.split("const GRAVEBOUND_OWNABLE_ENTITY_IDS", 1)[1].split("]);", 1)[0]
    assert 'id==="crypt_chariot")return "artillery"' in main
    assert 'id.includes("crypt_chariot"))return "warrior"' in main
    entity = json.loads((BP / "entities/crypt_chariot.json").read_text())["minecraft:entity"]
    assert "gravebound:follow_owner" in entity["component_groups"]
    assert "gravebound:enable_follow_owner" in entity["events"]
    assert "gravebound:disable_follow_owner" in entity["events"]
    assert entity["components"]["minecraft:shooter"]["def"] == "minecraft:shulker_bullet"
    assert entity["components"]["minecraft:behavior.ranged_attack"]["attack_radius"] == 25


def test_crypt_chariot_native_and_doctrine_rank_stats_are_consistent():
    entity = json.loads((BP / "entities/crypt_chariot.json").read_text())["minecraft:entity"]
    expected = {
        "base": (285, 18, 0.205, 0),
        "gravebound:elite": (370, 21, 0.2132, 1),
        "gravebound:champion": (484, 24, 0.2214, 2),
        "gravebound:legendary": (627, 30, 0.2296, 3),
        "gravebound:champion_soul_sniper": (484, 24, 0.2214, 16),
        "gravebound:champion_bone_ballista": (484, 24, 0.2214, 17),
        "gravebound:legendary_soul_sniper": (627, 30, 0.2296, 36),
        "gravebound:legendary_bone_ballista": (627, 30, 0.2296, 37),
    }
    import math
    for key, (hp, damage, speed, variant) in expected.items():
        block = entity["components"] if key == "base" else entity["component_groups"][key]
        assert block["minecraft:health"]["value"] == hp
        assert block["minecraft:attack"]["damage"] == damage
        assert math.isclose(block["minecraft:movement"]["value"], speed, rel_tol=1e-8)
        assert block.get("minecraft:variant", block.get("minecraft:mark_variant"))["value"] == variant


def test_crypt_chariot_uses_only_artillery_doctrine_appearances():
    entity = json.loads((BP / "entities/crypt_chariot.json").read_text())["minecraft:entity"]
    groups, events = entity["component_groups"], entity["events"]
    names = (
        "gravebound:champion_soul_sniper", "gravebound:champion_bone_ballista",
        "gravebound:legendary_soul_sniper", "gravebound:legendary_bone_ballista",
    )
    assert not any("ravager" in key or "oathbreaker" in key for key in groups)
    assert not any("ravager" in key or "oathbreaker" in key for key in events)
    for name in names:
        assert name in groups
        stage, doctrine = name.removeprefix("gravebound:").split("_", 1)
        event = events[f"gravebound:appearance_{stage}_{doctrine}"]
        assert event["add"]["component_groups"] == [name]
        assert set(names).issubset(event["remove"]["component_groups"])
        assert f"gravebound:{stage}" in event["remove"]["component_groups"]
    for key in ("gravebound:set_elite", "gravebound:set_champion", "gravebound:set_legendary"):
        assert set(names).issubset(events[key]["remove"]["component_groups"])


def test_crypt_chariot_ascended_pulse_and_owner_kill_credit_are_integrated():
    main = (BP / "scripts/main.js").read_text()
    pulse_start = main.index("function ascendedMissingSpeciesPulse")
    pulse_end = main.find("\\nfunction ", pulse_start + 1)
    pulse = main[pulse_start:] if pulse_end < 0 else main[pulse_start:pulse_end]
    assert 'else if(id==="crypt_chariot")' in pulse
    assert "hostileNear(entity,legendary?28:23).slice(0,legendary?10:7)" in pulse
    assert 't.applyDamage(Math.round((legendary?18:14)*scale),{cause:"magic",damagingEntity:entity})' in pulse
    assert 't.addEffect("slowness",140,{amplifier:1,showParticles:false})' in pulse
    assert "function resolveDamageSourceEntity(source,projectile)" in main
    assert "buildNecromancerKillCredit(dead)" in main
    assert "grantNecromancerKillProgress(ownerPlayer,credit)" in main
    assert "queueOfflineNecromancerKillCredit(ownerId,credit)" in main
