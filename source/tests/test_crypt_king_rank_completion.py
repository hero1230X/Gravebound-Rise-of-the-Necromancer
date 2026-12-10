"""Crypt King ritual-boss summon, phases, doctrines and owner progression checks."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BP = ROOT / "src" / "BP"
RP = ROOT / "src" / "RP"


def read(path):
    return json.loads(path.read_text())


def test_crypt_king_ritual_boss_binding_contract():
    main = (BP / "scripts/main.js").read_text()
    bosses = main.split("const BOSSES = [", 1)[1].split("const SOUL_RESONANCES = [", 1)[0]
    assert '{id:"crypt_king",name:"Crypt King",mana:300,rank:3,ritual:3,cores:1,souls:{ancient:18,warrior:20,sovereign:6}' in bosses
    spawn = main.split("function spawnUnit", 1)[1].split("function applyImprint", 1)[0]
    assert 'const altarRite=UNIQUE.some(x=>x.id===id)||BOSSES.some(x=>x.id===id)' in spawn
    assert 'if(BOSSES.some(x=>x.id===id)&&!boss)' in spawn
    assert 'if(boss&&bosses>=1)' in spawn
    assert 'if(altarRite&&!nearbyBlock(player,"gravebound:soul_altar",6))' in spawn
    assert 'const requiredCores=temp?0:(def.cores||0)' in spawn
    assert 'takeItem(player,"gravebound:soul_core",requiredCores)' in spawn
    assert 'addOwnerData(e,player,key,id,temp,boss,tx.imprint)' in spawn
    assert 'if(boss)e.setDynamicProperty("gravebound:boss_phase",1)' in main
    assert 'const roster={key,id,boss,temp,rank:0,created:Date.now()' in spawn
    assert 'boss?"Ritual boss bound."' in spawn


def test_crypt_king_is_owned_bulwark_and_warrior_soul():
    main = (BP / "scripts/main.js").read_text()
    ownable = main.split("const GRAVEBOUND_OWNABLE_ENTITY_IDS=new Set([", 1)[1].split("]);", 1)[0]
    assert '"gravebound:crypt_king"' in ownable
    assert 'if(["crypt_guardian","soul_colossus","crypt_king"].includes(id))return "bulwark"' in main
    assert 'if(id.includes("skeleton")||id.includes("zombie")||id.includes("pillager")||id.includes("vindicator")||id.includes("crypt_king")' in main
    assert 'function addOwnerData(e,player,key,kind,temporary,boss,imprint)' in main
    assert 'if(!syncOwnedUnitFollowBehavior(e,player,"follow"))throw new Error' in main
    assert 'const credit=buildNecromancerKillCredit(dead)' in main
    assert 'grantNecromancerKillProgress(ownerPlayer,credit)' in main
    assert 'queueOfflineNecromancerKillCredit(ownerId,credit)' in main


def test_crypt_king_rank_stats_and_bulwark_doctrines_are_compatible():
    entity = read(BP / "entities/crypt_king.json")["minecraft:entity"]
    assert entity["components"]["minecraft:health"]["value"] == 1150
    assert entity["components"]["minecraft:attack"]["damage"] == 36
    assert entity["components"]["minecraft:movement"]["value"] == 0.24
    expected = {
        "gravebound:elite": (1587, 44, 0.25, 1),
        "gravebound:champion": (2093, 53, 0.259, 2),
        "gravebound:legendary": (2818, 66, 0.274, 3),
        "gravebound:champion_bastion": (2093, 53, 0.259, 12),
        "gravebound:legendary_bastion": (2818, 66, 0.274, 32),
        "gravebound:champion_grave_sentinel": (2093, 53, 0.259, 13),
        "gravebound:legendary_grave_sentinel": (2818, 66, 0.274, 33),
    }
    for name, (hp, attack, speed, variant) in expected.items():
        group = entity["component_groups"][name]
        assert group["minecraft:health"]["value"] == hp
        assert group["minecraft:attack"]["damage"] == attack
        assert abs(group["minecraft:movement"]["value"] - speed) < 1e-8
        assert group["minecraft:variant"]["value"] == variant
    doctrine_groups = [name for name in expected if "bastion" in name or "grave_sentinel" in name]
    for event_name in ("gravebound:set_elite", "gravebound:set_champion", "gravebound:set_legendary",
                       "gravebound:appearance_champion_bastion", "gravebound:appearance_legendary_bastion",
                       "gravebound:appearance_champion_grave_sentinel", "gravebound:appearance_legendary_grave_sentinel"):
        assert set(doctrine_groups).issubset(entity["events"][event_name]["remove"]["component_groups"])
    for doctrine, group in (
        ("champion_bastion", "gravebound:champion_bastion"),
        ("legendary_bastion", "gravebound:legendary_bastion"),
        ("champion_grave_sentinel", "gravebound:champion_grave_sentinel"),
        ("legendary_grave_sentinel", "gravebound:legendary_grave_sentinel"),
    ):
        assert entity["events"][f"gravebound:appearance_{doctrine}"]["add"]["component_groups"] == [group]
    main = (BP / "scripts/main.js").read_text()
    assert '{id:"bastion",name:"Bastion Warden",role:"Bulwark",roleKey:"bulwark",primary:true' in main
    assert '{id:"grave_sentinel",name:"Grave Sentinel",role:"Intercessor",roleKey:"bulwark"' in main


def test_three_phase_boss_escalation_and_crypt_stalker_guard():
    main = (BP / "scripts/main.js").read_text()
    assert 'function bossStageForHealthRatio(ratio){return ratio<=0.30?3:ratio<=0.66?2:1;}' in main
    assert 'function bossWaveSize(stage){return stage===2?2:stage>=3?3:0;}' in main
    assert 'const base={"crypt_king":1150,"hollow_king":1500,"abyssal_colossus":2200}' in main
    assert 'const minion=id==="abyssal_colossus"?"gravebound:soul_devourer":id==="hollow_king"?"gravebound:void_revenant":"gravebound:crypt_stalker"' in main
    assert 'entity.addTag("gb_boss_add")' in main
    assert 'if(id==="crypt_king")entity.addEffect("resistance",700,{amplifier:phase,showParticles:true})' in main
    assert 'if(id==="crypt_king")' in main
    assert 'if(phase>=3&&pulse%2===0)' in main
    assert 'const radius=phase>=3?6.1:phase>=2?5.2:4.6' in main
    assert 't.applyDamage(10+phase*3,{cause:"entityAttack",damagingEntity:entity})' in main
    assert 't.applyDamage(20,{cause:"entityAttack",damagingEntity:entity})' in main
    assert 'addOwnerData(add,ownerPlayer,keygen(),minion.split(":").pop(),true,false' in main


def test_boss_signatures_never_hit_players_or_owned_allies():
    main = (BP / "scripts/main.js").read_text()
    assert 'if(t.id===entity.id||t.typeId==="minecraft:player"||t.hasTag("gb_owned"))return false;' in main
    assert 'if(t.id===bossId||t.typeId==="minecraft:player"||t.hasTag("gb_owned"))return false;' in main
    assert 'if(e.hasTag("gb_boss")){bossPhase(e);if(getAdminSettings().bossSignatures)bossSignaturePulse(e,player);}' in main


def test_six_personal_evolution_marks_remain_separate_from_rank_variants():
    entity = read(BP / "entities/crypt_king.json")["minecraft:entity"]
    marks = {
        "gravebound:visual_spectral_ascendant": 1,
        "gravebound:visual_royal_ascendant": 2,
        "gravebound:visual_corrupted_ascendant": 3,
        "gravebound:visual_spectral_exalted": 4,
        "gravebound:visual_royal_exalted": 5,
        "gravebound:visual_corrupted_exalted": 6,
    }
    for group, mark in marks.items():
        assert entity["component_groups"][group]["minecraft:mark_variant"]["value"] == mark
        event = entity["events"][group.replace("visual_", "set_visual_")]
        assert event["add"]["component_groups"] == [group]
