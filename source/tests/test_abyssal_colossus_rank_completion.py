"""Abyssal Colossus ritual boss, ownership and undertow regression checks."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BP = ROOT / "src" / "BP"


def test_abyssal_colossus_ritual_boss_summon_contract():
    main = (BP / "scripts/main.js").read_text()
    bosses = main.split("const BOSSES = [", 1)[1].split("const SOUL_RESONANCES = [", 1)[0]
    assert '{id:"abyssal_colossus",name:"Abyssal Colossus",mana:620,rank:5,ritual:4,cores:3,hearts:2,souls:{void:30,ancient:24,sovereign:18,refined:6}' in bosses
    spawn = main.split("function spawnUnit", 1)[1].split("function applyImprint", 1)[0]
    assert 'if(BOSSES.some(x=>x.id===id)&&!boss)' in spawn
    assert 'if(boss&&bosses>=1)' in spawn
    assert 'if(altarRite&&!nearbyBlock(player,"gravebound:soul_altar",6))' in spawn
    assert 'const requiredCores=temp?0:(def.cores||0),requiredHearts=temp?0:(def.hearts||0)' in spawn
    assert 'takeItem(player,"gravebound:soul_core",requiredCores)' in spawn
    assert 'takeItem(player,"gravebound:eclipse_heart",requiredHearts)' in spawn
    assert 'addOwnerData(e,player,key,id,temp,boss,tx.imprint)' in spawn
    assert 'const roster={key,id,boss,temp,rank:0,created:Date.now()' in spawn
    assert 'if(boss)e.setDynamicProperty("gravebound:boss_phase",1)' in main


def test_abyssal_colossus_is_owned_sovereign_and_hexer():
    main = (BP / "scripts/main.js").read_text()
    ownable = main.split("const GRAVEBOUND_OWNABLE_ENTITY_IDS=new Set([", 1)[1].split("]);", 1)[0]
    assert '"gravebound:abyssal_colossus"' in ownable
    classification = main.split("function classifySoul", 1)[1].split("function isHostileEntity", 1)[0]
    assert 'id.includes("abyssal_colossus")' in classification
    assert 'if(["ashen_revenant","eclipse_abomination","hollow_king","abyssal_colossus"].includes(id))return "hexer"' in main
    role = main.split("function legionCombatRole", 1)[1].split("function legionHealthRatio", 1)[0]
    assert '["ashen_revenant","eclipse_abomination","hollow_king","abyssal_colossus"].includes(id))return "hexer"' in role
    assert '{id:"harbinger",name:"Soul Harbinger",role:"Hexer",roleKey:"hexer",primary:true' in main
    assert '{id:"plague_oracle",name:"Plague Oracle",role:"Area Controller",roleKey:"hexer"' in main
    assert 'function addOwnerData(e,player,key,kind,temporary,boss,imprint)' in main
    assert 'if(!syncOwnedUnitFollowBehavior(e,player,"follow"))throw new Error' in main
    assert "buildNecromancerKillCredit(dead)" in main
    assert "grantNecromancerKillProgress(ownerPlayer,credit)" in main
    assert "queueOfflineNecromancerKillCredit(ownerId,credit)" in main


def test_abyssal_colossus_rank_stats_and_doctrine_variants():
    entity = json.loads((BP / "entities/abyssal_colossus.json").read_text())["minecraft:entity"]
    assert entity["components"]["minecraft:health"]["value"] == 2200
    assert entity["components"]["minecraft:attack"]["damage"] == 52
    assert entity["components"]["minecraft:movement"]["value"] == 0.21
    expected = {
        "gravebound:elite": (3036, 63, 0.218, 1),
        "gravebound:champion": (4004, 77, 0.227, 2),
        "gravebound:legendary": (5390, 95, 0.239, 3),
        "gravebound:champion_harbinger": (4004, 77, 0.227, 20),
        "gravebound:legendary_harbinger": (5390, 95, 0.239, 40),
        "gravebound:champion_plague_oracle": (4004, 77, 0.227, 21),
        "gravebound:legendary_plague_oracle": (5390, 95, 0.239, 41),
    }
    for name, (hp, attack, speed, variant) in expected.items():
        group = entity["component_groups"][name]
        assert group["minecraft:health"]["value"] == hp
        assert group["minecraft:attack"]["damage"] == attack
        assert abs(group["minecraft:movement"]["value"] - speed) < 1e-8
        assert group["minecraft:variant"]["value"] == variant
    for event_name in (
        "gravebound:set_elite", "gravebound:set_champion", "gravebound:set_legendary",
        "gravebound:appearance_champion_harbinger", "gravebound:appearance_legendary_harbinger",
        "gravebound:appearance_champion_plague_oracle", "gravebound:appearance_legendary_plague_oracle",
    ):
        removed = entity["events"][event_name]["remove"]["component_groups"]
        assert all(name in removed for name in expected if "harbinger" in name or "plague_oracle" in name)


def test_three_stage_pressure_boss_and_soul_devourer_reinforcements():
    main = (BP / "scripts/main.js").read_text()
    assert "function bossStageForHealthRatio(ratio){return ratio<=0.30?3:ratio<=0.66?2:1;}" in main
    assert "function bossWaveSize(stage){return stage===2?2:stage>=3?3:0;}" in main
    assert 'const base={"crypt_king":1150,"hollow_king":1500,"abyssal_colossus":2200}' in main
    assert 'id==="abyssal_colossus"?"gravebound:soul_devourer"' in main
    assert 'add.triggerEvent("gravebound:make_boss_ally")' in main
    assert 'entity.addTag("gb_boss_add")' in main
    assert 'abyssal_colossus:["The Abyssal Colossus begins drawing quarry into its undertow.","The undertow now collapses in two successive pressure waves."]' in main
    assert 'for(const target of bossTargets(entity,owner,14))' in main
    assert 'entity.addEffect("resistance",700,{amplifier:phase-1,showParticles:true})' in main


def test_abyssal_undertow_telegraph_and_phase_scaling():
    main = (BP / "scripts/main.js").read_text()
    pulse = main.split("function bossSignaturePulse", 1)[1].split("function bossPhase", 1)[0]
    assert 'id==="abyssal_colossus"?17:15' in pulse
    assert 'const targetsNow=targets.slice(0,14);const outer=phase>=3?9.5:phase>=2?8.1:7.2' in pulse
    assert 'ringFX(dim,origin,outer,30)' in pulse
    assert 'if(phase>=2)' in pulse and 't.applyImpulse({x:(dx/len)*(phase>=3?0.34:0.25),y:0.07,z:(dz/len)*(phase>=3?0.34:0.25)})' in pulse
    assert 'if(phase>=3)' in pulse
    assert 'const inner=bossTargetsAt(dim,origin,entity.id,ownerId,4.7)' in pulse
    assert 'const outerVictims=bossTargetsAt(dim,origin,entity.id,ownerId,outer)' in pulse
    assert 't.applyDamage(12,{cause:"magic",damagingEntity:entity})' in pulse
    assert 't.applyDamage(13,{cause:"magic",damagingEntity:entity})' in pulse
    assert 't.applyDamage(12+phase*3,{cause:"magic",damagingEntity:entity})' in pulse


def test_boss_signature_targets_never_include_players_or_owned_allies():
    main = (BP / "scripts/main.js").read_text()
    target_filter = main.split("function bossTargetsAt", 1)[1].split("function bossStageForHealthRatio", 1)[0]
    assert 'if(t.id===bossId||t.typeId==="minecraft:player"||t.hasTag("gb_owned"))return false;' in target_filter
    assert 'return isHostileEntity(t);' in target_filter
    assert "buildNecromancerKillCredit(dead)" in main
    assert "queueOfflineNecromancerKillCredit(ownerId,credit)" in main


def test_six_personal_evolution_marks_are_preserved_separately():
    entity = json.loads((BP / "entities/abyssal_colossus.json").read_text())["minecraft:entity"]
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

def test_boss_reinforcements_remain_owned_when_summoner_is_offline():
    main = (BP / "scripts/main.js").read_text()
    helper = main.split("function addBossReinforcementOwnerData", 1)[1].split("function bossPhase", 1)[0]
    assert 'if(!entity||!owner)return false;' in helper
    assert 'entity.addTag(OWNER_PREFIX+safeTag(owner))' in helper
    assert 'entity.addTag("gb_owned")' in helper
    assert 'entity.setDynamicProperty("gravebound:owner",owner)' in helper
    assert 'entity.setDynamicProperty("gravebound:temp_until",Date.now()+180000)' in helper
    phase = main.split("function bossPhase", 1)[1].split("function huntRoleForType", 1)[0]
    assert 'const owner=String(entity.getDynamicProperty("gravebound:owner")||"")' in phase
    assert 'add.triggerEvent("gravebound:make_boss_ally")' in phase
    assert 'addBossReinforcementOwnerData(add,owner)' in phase
    assert "ownerPlayer" not in phase
    record = main.split("function recordUnitKill", 1)[1].split("function createUnitChronicleEntry", 1)[0]
    assert 'killer.getDynamicProperty("gravebound:owner")' in record
    assert "grantNecromancerKillProgress(ownerPlayer,credit)" in record
    assert "queueOfflineNecromancerKillCredit(ownerId,credit)" in record

