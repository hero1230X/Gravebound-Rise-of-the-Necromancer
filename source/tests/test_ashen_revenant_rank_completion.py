"""Ashen Revenant exotic discovery, Bulwark role and rank completion checks."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
BP = ROOT / "src" / "BP"
RP = ROOT / "src" / "RP"

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def test_ashen_revenant_is_discovery_gated_but_not_free():
    main = (BP / "scripts/main.js").read_text(encoding="utf-8")
    summons = main.split("const SUMMONS = [", 1)[1].split("const UNIQUE = [", 1)[0]
    assert '{id:"ashen_revenant",name:"Ashen Revenant",mana:185,rank:3,ritual:3,souls:{warrior:8,ancient:7,void:3}' in summons
    assert 'const EXOTIC_SUMMONS = new Set(["ashen_revenant","void_revenant","soul_devourer"]);' in main
    assert 'EXOTIC_SUMMONS.has(x.id)||(p.exoticDiscoveries||[]).includes(x.id)' in main
    spawn = main.split("function spawnUnit", 1)[1].split("function applyImprint", 1)[0]
    assert 'EXOTIC_SUMMONS.has(id)&&!(p.exoticDiscoveries||[]).includes(id)' in spawn
    assert 'const tx=transaction(p,Math.ceil(mana),souls)' in spawn
    assert 'p.units.push(roster)' in spawn

def test_offline_exotic_discovery_is_queued_and_restored_to_owner():
    main = (BP / "scripts/main.js").read_text(encoding="utf-8")
    queue = main.split("function pendingExoticDiscoveryProperty", 1)[1].split("function recordExoticEncounterDiscovery", 1)[0]
    assert 'function queueOfflineExoticDiscovery(owner,id)' in queue
    assert 'if(!owner||!EXOTIC_SUMMONS.has(id))return false;' in queue
    assert 'pending.includes(id)' in queue
    assert 'world.setDynamicProperty(property,JSON.stringify(pending.slice(-16)))' in queue
    assert 'function applyOfflineExoticDiscoveries(player,profile)' in queue
    assert 'profile.exoticDiscoveries.push(id)' in queue
    assert 'if(added.length&&!saveProfile(player,profile)){' in queue
    assert 'restoreProfileState(profile,profileBefore);' in queue
    assert 'world.setDynamicProperty(property,undefined)' in queue
    record = main.split("function recordExoticEncounterDiscovery", 1)[1].split("function resolveDamageSourceEntity", 1)[0]
    assert 'resolveDamageSourceEntity(killer)' in record
    assert 'if(!player)return queueOfflineExoticDiscovery(ownerId,id);' in record
    restore = main.split("function applyOfflineRosterRemovals", 1)[1].split("function openLichdom", 1)[0]
    assert 'applyOfflineExoticDiscoveries(player,p)' in restore

def test_cinder_bastion_uses_bulwark_doctrines_not_hexer_doctrines():
    main = (BP / "scripts/main.js").read_text(encoding="utf-8")
    role = main.split("function legionCombatRole", 1)[1].split("function legionHealthRatio", 1)[0]
    assert 'if(["crypt_guardian","soul_colossus","crypt_king","ashen_revenant"].includes(id))return "bulwark"' in role
    assert 'if(["eclipse_abomination","hollow_king","abyssal_colossus"].includes(id))return "hexer"' in role
    assert '{id:"bastion",name:"Bastion Warden",role:"Bulwark",roleKey:"bulwark",primary:true' in main
    assert '{id:"grave_sentinel",name:"Grave Sentinel",role:"Intercessor",roleKey:"bulwark"' in main

def test_ashen_revenant_rank_stats_and_bulwark_appearance_events():
    entity = read(BP / "entities/ashen_revenant.json")["minecraft:entity"]
    assert entity["components"]["minecraft:health"]["value"] == 96
    assert entity["components"]["minecraft:attack"]["damage"] == 15
    assert entity["components"]["minecraft:movement"]["value"] == 0.25
    expected = {
        "gravebound:elite": (133, 18, 0.26, 1),
        "gravebound:champion": (175, 22, 0.27, 2),
        "gravebound:legendary": (236, 27, 0.285, 3),
        "gravebound:champion_bastion": (175, 22, 0.27, 12),
        "gravebound:legendary_bastion": (236, 27, 0.285, 32),
        "gravebound:champion_grave_sentinel": (175, 22, 0.27, 13),
        "gravebound:legendary_grave_sentinel": (236, 27, 0.285, 33),
    }
    for name, (hp, attack, speed, variant) in expected.items():
        group = entity["component_groups"][name]
        assert group["minecraft:health"]["value"] == hp
        assert group["minecraft:attack"]["damage"] == attack
        assert abs(group["minecraft:movement"]["value"] - speed) < 1e-8
        assert group["minecraft:variant"]["value"] == variant
    doctrine_groups = [name for name in expected if "bastion" in name or "grave_sentinel" in name]
    for event_name in (
        "gravebound:set_elite", "gravebound:set_champion", "gravebound:set_legendary",
        "gravebound:appearance_champion_bastion", "gravebound:appearance_legendary_bastion",
        "gravebound:appearance_champion_grave_sentinel", "gravebound:appearance_legendary_grave_sentinel",
    ):
        assert set(doctrine_groups).issubset(entity["events"][event_name]["remove"]["component_groups"])
    for event_name, group in (
        ("gravebound:appearance_champion_bastion", "gravebound:champion_bastion"),
        ("gravebound:appearance_legendary_bastion", "gravebound:legendary_bastion"),
        ("gravebound:appearance_champion_grave_sentinel", "gravebound:champion_grave_sentinel"),
        ("gravebound:appearance_legendary_grave_sentinel", "gravebound:legendary_grave_sentinel"),
    ):
        assert entity["events"][event_name]["add"]["component_groups"] == [group]
    assert not any("harbinger" in name or "plague_oracle" in name for name in entity["component_groups"])

def test_cinder_bastion_signature_protects_allies_and_denies_area():
    main = (BP / "scripts/main.js").read_text(encoding="utf-8")
    assert 'else if(id==="ashen_revenant"){' in main
    pulse = main.split('else if(id==="ashen_revenant"){', 1)[1].split('}else if(id==="skeletal_thrall")', 1)[0]
    assert 'const allies=alliesNear(entity,radius)' in pulse
    assert 'const foes=hostileNear(entity,radius)' in pulse
    assert 'entity.addEffect("resistance",duration' in pulse
    assert 'ally.addEffect("resistance",duration' in pulse
    assert 'ally.addEffect("absorption",90' in pulse
    assert 'foe.addEffect("slowness"' in pulse
    assert 'foe.addEffect("weakness"' in pulse
    assert 'foe.setOnFire(2,true)' in pulse
    assert 'particle(entity.dimension,"bone_ward"' in pulse

def test_ashen_revenant_models_have_rank_doctrine_and_evolution_anchors():
    entity = read(RP / "entity/ashen_revenant.entity.json")["minecraft:client_entity"]["description"]
    assert entity["geometry"]["champion_bastion"] == "geometry.gravebound.ashen_revenant_champion_bastion"
    assert entity["geometry"]["legendary_bastion"] == "geometry.gravebound.ashen_revenant_legendary_bastion"
    assert entity["geometry"]["champion_grave_sentinel"] == "geometry.gravebound.ashen_revenant_champion_grave_sentinel"
    assert entity["geometry"]["legendary_grave_sentinel"] == "geometry.gravebound.ashen_revenant_legendary_grave_sentinel"
    files = sorted((RP / "models/entity").glob("ashen_revenant*.geo.json"))
    geometry_count = 0
    for path in files:
        model = read(path)
        for geometry in model["minecraft:geometry"]:
            geometry_count += 1
            bones = {bone["name"]: bone for bone in geometry["bones"]}
            for bone_name, locator in (
                ("charred_trunk", "cinder_core"), ("stag_skull", "cinder_crown"),
                ("branch_left", "ash_ward_left"), ("branch_right", "ash_ward_right"),
            ):
                assert locator in bones[bone_name].get("locators", {}), (path, geometry["description"]["identifier"], locator)
    assert geometry_count == 15
    bp_entity = read(BP / "entities/ashen_revenant.json")["minecraft:entity"]
    marks = {
        "gravebound:visual_spectral_ascendant": 1, "gravebound:visual_royal_ascendant": 2,
        "gravebound:visual_corrupted_ascendant": 3, "gravebound:visual_spectral_exalted": 4,
        "gravebound:visual_royal_exalted": 5, "gravebound:visual_corrupted_exalted": 6,
    }
    for group, mark in marks.items():
        assert bp_entity["component_groups"][group]["minecraft:mark_variant"]["value"] == mark
        event = bp_entity["events"][group.replace("visual_", "set_visual_")]
        assert event["add"]["component_groups"] == [group]
