"""Archlich Champion and Legendary rank-effect regression checks."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RP = ROOT / "src" / "RP"
BP = ROOT / "src" / "BP"


def test_rank_selectors_cover_specialist_variants():
    desc = json.loads((RP / "entity/archlich.entity.json").read_text())["minecraft:client_entity"]["description"]
    assert {"archlich_champion_mote": "query.is_variant(2) || query.is_variant(20) || query.is_variant(21)"} in desc["scripts"]["animate"]
    assert {"archlich_legendary_crown": "query.is_variant(3) || query.is_variant(40) || query.is_variant(41)"} in desc["scripts"]["animate"]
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
    expected = {
        "gravebound:elite": (309, 13, 0.2756, 1),
        "gravebound:champion": (405, 15, 0.2862, 2),
        "gravebound:legendary": (524, 18, 0.2968, 3),
        "gravebound:champion_harbinger": (405, 15, 0.2862, 20),
        "gravebound:champion_plague_oracle": (405, 15, 0.2862, 21),
        "gravebound:legendary_harbinger": (524, 18, 0.2968, 40),
        "gravebound:legendary_plague_oracle": (524, 18, 0.2968, 41),
    }
    for key, (hp, attack, speed, variant) in expected.items():
        block = groups[key]
        assert block["minecraft:health"]["value"] == hp
        assert block["minecraft:attack"]["damage"] == attack
        assert abs(block["minecraft:movement"]["value"] - speed) < 1e-8
        assert block["minecraft:variant"]["value"] == variant
    assert not any("soul_sniper" in key or "bone_ballista" in key for key in groups)
    events = entity["events"]
    doctrine_names = tuple(key for key in expected if "harbinger" in key or "plague_oracle" in key)
    for key in ("gravebound:set_elite", "gravebound:set_champion", "gravebound:set_legendary"):
        assert set(doctrine_names).issubset(events[key]["remove"]["component_groups"])
    for name in doctrine_names:
        stage, doctrine = name.removeprefix("gravebound:").split("_", 1)
        event = events[f"gravebound:appearance_{stage}_{doctrine}"]
        assert event["add"]["component_groups"] == [name]
        assert set(doctrine_names).issubset(event["remove"]["component_groups"])


def test_archlich_is_native_rank_five_owned_arcane_hexer_with_owner_progression():
    main = (BP / "scripts/main.js").read_text()
    assert '{id:"archlich",name:"Archlich",mana:290,rank:5,ritual:4,souls:{arcane:15,sovereign:5,void:8,ancient:7}' in main
    ownable = main.split("GRAVEBOUND_OWNABLE_ENTITY_IDS=new Set([", 1)[1].split("]);", 1)[0]
    assert '"gravebound:archlich"' in ownable
    assert 'id.includes("archlich")' in main.split("function classifySoul", 1)[1].split("function isHostileEntity", 1)[0]
    assert 'id==="plague_hierophant"||id==="archlich")return "hexer"' in main
    assert "buildNecromancerKillCredit(dead)" in main
    assert "grantNecromancerKillProgress(ownerPlayer,credit)" in main
    assert "queueOfflineNecromancerKillCredit(ownerId,credit)" in main
    assert "recordExoticEncounterDiscovery(dead,killer)" in main


def test_archlich_keeps_flight_ranged_attacks_and_both_ascended_pulses():
    entity = json.loads((BP / "entities/archlich.json").read_text())["minecraft:entity"]
    components = entity["components"]
    assert components["minecraft:can_fly"] == {}
    assert components["minecraft:movement.fly"] == {}
    assert components["minecraft:navigation.fly"]["can_path_from_air"] is True
    assert components["minecraft:shooter"]["def"] == "minecraft:shulker_bullet"
    assert components["minecraft:behavior.ranged_attack"]["attack_radius"] == 30
    main = (BP / "scripts/main.js").read_text()
    start = main.index("function ascendedSpeciesPulse")
    end = main.index("function ascendedMissingSpeciesPulse", start)
    standard = main[start:end]
    assert 'id==="archlich"' in standard
    assert 'hostileNear(entity,25).slice(0,4)' in standard
    assert 't.addEffect("weakness",100,{amplifier:0,showParticles:false})' in standard
    assert 't.addEffect("slowness",75,{amplifier:0,showParticles:false})' in standard
    ascended = main[end:]
    assert 'id==="archlich"' in ascended
    assert 'hostileNear(entity,legendary?32:27).slice(0,legendary?8:5)' in ascended
    assert 't.addEffect("weakness",legendary?160:125,{amplifier:1,showParticles:false})' in ascended
    assert 't.addEffect("slowness",legendary?130:95,{amplifier:1,showParticles:false})' in ascended
