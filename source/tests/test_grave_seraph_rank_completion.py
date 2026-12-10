"""Grave Seraph summon, ownership, progression and support-role completion checks."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BP = ROOT / "src" / "BP"


def test_grave_seraph_is_a_ritual_native_unique_summon():
    main = (BP / "scripts/main.js").read_text()
    unique = main.split("const UNIQUE = [", 1)[1].split("const BOSSES = [", 1)[0]
    assert '{id:"grave_seraph",name:"Grave Seraph",mana:330,rank:4,ritual:4,cores:2,souls:{ancient:12,arcane:14,sovereign:8,refined:2}' in unique
    spawn = main.split("function spawnUnit", 1)[1].split("function applyImprint", 1)[0]
    assert 'const altarRite=UNIQUE.some(x=>x.id===id)||BOSSES.some(x=>x.id===id)' in spawn
    assert 'if(UNIQUE.some(x=>x.id===id)&&!opts.ritual)' in spawn
    assert 'if(altarRite&&!nearbyBlock(player,"gravebound:soul_altar",6))' in spawn
    assert 'const requiredCores=temp?0:(def.cores||0)' in spawn
    assert 'takeItem(player,"gravebound:soul_core",requiredCores)' in spawn
    assert 'spawnEntity(`gravebound:${id}`,pos)' in spawn


def test_grave_seraph_is_owned_and_sovereign_classified():
    main = (BP / "scripts/main.js").read_text()
    ownable = main.split("GRAVEBOUND_OWNABLE_ENTITY_IDS=new Set([", 1)[1].split("]);", 1)[0]
    assert '"gravebound:grave_seraph"' in ownable
    classification = main.split("function classifySoul", 1)[1].split("function isHostileEntity", 1)[0]
    assert 'id.includes("grave_seraph"))return "sovereign"' in classification
    assert 'function addOwnerData(e,player,key,kind,temporary,boss,imprint)' in main
    assert 'if(!syncOwnedUnitFollowBehavior(e,player,"follow"))throw new Error' in main


def test_grave_seraph_support_role_and_both_support_doctrines():
    main = (BP / "scripts/main.js").read_text()
    assert 'if(id==="grave_seraph")return "support"' in main
    assert '{id:"grave_cantor",name:"Grave Cantor",role:"Field Medic",roleKey:"support",primary:true' in main
    assert '{id:"soul_shepherd",name:"Soul Shepherd",role:"Ward Keeper",roleKey:"support"' in main
    entity = json.loads((BP / "entities/grave_seraph.json").read_text())["minecraft:entity"]
    expected = {
        "gravebound:champion_grave_cantor": (564, 37, 0.346, 18),
        "gravebound:legendary_grave_cantor": (760, 46, 0.365, 38),
        "gravebound:champion_soul_shepherd": (564, 37, 0.346, 19),
        "gravebound:legendary_soul_shepherd": (760, 46, 0.365, 39),
    }
    groups = entity["component_groups"]
    for name, (hp, attack, speed, variant) in expected.items():
        group = groups[name]
        assert group["minecraft:health"]["value"] == hp
        assert group["minecraft:attack"]["damage"] == attack
        assert abs(group["minecraft:movement"]["value"] - speed) < 1e-8
        assert group["minecraft:variant"]["value"] == variant
    events = entity["events"]
    doctrine_groups = list(expected)
    for event_name in ("gravebound:set_elite", "gravebound:set_champion", "gravebound:set_legendary",
                       "gravebound:appearance_champion_grave_cantor", "gravebound:appearance_legendary_grave_cantor",
                       "gravebound:appearance_champion_soul_shepherd", "gravebound:appearance_legendary_soul_shepherd"):
        assert set(doctrine_groups).issubset(events[event_name]["remove"]["component_groups"])
    for doctrine, group in (("champion_grave_cantor", "gravebound:champion_grave_cantor"),
                            ("legendary_grave_cantor", "gravebound:legendary_grave_cantor"),
                            ("champion_soul_shepherd", "gravebound:champion_soul_shepherd"),
                            ("legendary_soul_shepherd", "gravebound:legendary_soul_shepherd")):
        event = events[f"gravebound:appearance_{doctrine}"]
        assert event["add"]["component_groups"] == [group]


def test_base_and_ascended_seraph_pulses_scale_as_a_support_unit():
    main = (BP / "scripts/main.js").read_text()
    start = main.index("function abilityPulse")
    end = main.index("function missingSpeciesPulse", start)
    pulse = main[start:end]
    assert 'id==="grave_seraph"' in pulse
    assert 'for(const a of alliesNear(entity,10))' in pulse
    assert 'a.addEffect("regeneration",90,{amplifier:rank>=3?1:0,showParticles:false})' in pulse
    assert 'a.addEffect("resistance",65,{amplifier:0,showParticles:false})' in pulse
    start = main.index("function ascendedSpeciesPulse")
    end = main.index("function ascendedMissingSpeciesPulse", start)
    ascended = main[start:end]
    assert 'id==="grave_seraph"' in ascended
    assert 'alliesNear(entity,legendary?13:10)' in ascended
    assert 'a.addEffect("regeneration",legendary?140:100,{amplifier:legendary?2:1,showParticles:false})' in ascended
    assert 'a.addEffect("resistance",100,{amplifier:legendary?1:0,showParticles:false})' in ascended
    assert 'a.addEffect("absorption",100,{amplifier:1,showParticles:false})' in ascended
    assert 'hostileNear(entity,legendary?8:6)' in ascended


def test_owned_undead_kills_share_necromancer_progression_and_offline_queue():
    main = (BP / "scripts/main.js").read_text()
    assert "buildNecromancerKillCredit(dead)" in main
    assert "grantNecromancerKillProgress(ownerPlayer,credit)" in main
    assert "queueOfflineNecromancerKillCredit(ownerId,credit)" in main
    assert 'addSoul(player,kind,amount,"owned_undead:offline",null,null,{kind,total},true)' in main
