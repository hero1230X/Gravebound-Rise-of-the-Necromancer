"""Hollow King ritual boss, Hexer ascension and progression regression checks."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BP = ROOT / "src" / "BP"


def test_hollow_king_ritual_boss_summon_contract():
    main = (BP / "scripts/main.js").read_text()
    bosses = main.split("const BOSSES = [", 1)[1].split("const SOUL_RESONANCES = [", 1)[0]
    assert '{id:"hollow_king",name:"The Hollow King",mana:480,rank:5,ritual:4,cores:2,hearts:1,souls:{ancient:24,void:24,sovereign:14,refined:4}' in bosses
    spawn = main.split("function spawnUnit", 1)[1].split("function applyImprint", 1)[0]
    assert 'if(BOSSES.some(x=>x.id===id)&&!boss)' in spawn
    assert 'if(boss&&bosses>=1)' in spawn
    assert 'if(altarRite&&!nearbyBlock(player,"gravebound:soul_altar",6))' in spawn
    assert 'const requiredCores=temp?0:(def.cores||0),requiredHearts=temp?0:(def.hearts||0)' in spawn
    assert 'takeItem(player,"gravebound:soul_core",requiredCores)' in spawn
    assert 'takeItem(player,"gravebound:eclipse_heart",requiredHearts)' in spawn
    assert 'addOwnerData(e,player,key,id,temp,boss,tx.imprint)' in spawn
    assert 'if(boss)e.setDynamicProperty("gravebound:boss_phase",1)' in main
    assert 'const roster={key,id,boss,temp,rank:0,created:Date.now()' in spawn


def test_hollow_king_is_owned_void_classified_and_hexer_role():
    main = (BP / "scripts/main.js").read_text()
    ownable = main.split("const GRAVEBOUND_OWNABLE_ENTITY_IDS=new Set([", 1)[1].split("]);", 1)[0]
    assert '"gravebound:hollow_king"' in ownable
    classification = main.split("function classifySoul", 1)[1].split("function isHostileEntity", 1)[0]
    assert 'id.includes("hollow_king")||id.includes("eclipse_abomination"))return "void"' in classification
    assert 'if(["ashen_revenant","eclipse_abomination","hollow_king","abyssal_colossus"].includes(id))return "hexer"' in main
    assert '{id:"harbinger",name:"Soul Harbinger",role:"Hexer",roleKey:"hexer",primary:true' in main
    assert '{id:"plague_oracle",name:"Plague Oracle",role:"Area Controller",roleKey:"hexer"' in main
    assert 'function addOwnerData(e,player,key,kind,temporary,boss,imprint)' in main
    assert 'if(!syncOwnedUnitFollowBehavior(e,player,"follow"))throw new Error' in main
    assert "buildNecromancerKillCredit(dead)" in main
    assert "grantNecromancerKillProgress(ownerPlayer,credit)" in main
    assert "queueOfflineNecromancerKillCredit(ownerId,credit)" in main


def test_hollow_king_rank_stats_and_hexer_doctrine_events():
    entity = json.loads((BP / "entities/hollow_king.json").read_text())["minecraft:entity"]
    assert entity["components"]["minecraft:health"]["value"] == 1500
    assert entity["components"]["minecraft:attack"]["damage"] == 44
    assert entity["components"]["minecraft:movement"]["value"] == 0.28
    expected = {
        "gravebound:elite": (2070, 54, 0.291, 1),
        "gravebound:champion": (2730, 65, 0.302, 2),
        "gravebound:legendary": (3675, 80, 0.319, 3),
        "gravebound:champion_harbinger": (2730, 65, 0.302, 20),
        "gravebound:legendary_harbinger": (3675, 80, 0.319, 40),
        "gravebound:champion_plague_oracle": (2730, 65, 0.302, 21),
        "gravebound:legendary_plague_oracle": (3675, 80, 0.319, 41),
    }
    for name, (hp, attack, speed, variant) in expected.items():
        group = entity["component_groups"][name]
        assert group["minecraft:health"]["value"] == hp
        assert group["minecraft:attack"]["damage"] == attack
        assert abs(group["minecraft:movement"]["value"] - speed) < 1e-8
        assert group["minecraft:variant"]["value"] == variant
    doctrines = [name for name in expected if "harbinger" in name or "plague_oracle" in name]
    for event_name in (
        "gravebound:set_elite", "gravebound:set_champion", "gravebound:set_legendary",
        "gravebound:appearance_champion_harbinger", "gravebound:appearance_legendary_harbinger",
        "gravebound:appearance_champion_plague_oracle", "gravebound:appearance_legendary_plague_oracle",
    ):
        assert set(doctrines).issubset(entity["events"][event_name]["remove"]["component_groups"])
    for doctrine in ("champion_harbinger", "legendary_harbinger", "champion_plague_oracle", "legendary_plague_oracle"):
        event = entity["events"][f"gravebound:appearance_{doctrine}"]
        assert event["add"]["component_groups"] == [f"gravebound:{doctrine}"]


def test_three_phase_rift_boss_and_void_revenant_reinforcements():
    main = (BP / "scripts/main.js").read_text()
    assert "function bossStageForHealthRatio(ratio){return ratio<=0.30?3:ratio<=0.66?2:1;}" in main
    assert "function bossWaveSize(stage){return stage===2?2:stage>=3?3:0;}" in main
    assert 'const base={"crypt_king":1150,"hollow_king":1500,"abyssal_colossus":2200}' in main
    assert 'id==="hollow_king"?"gravebound:void_revenant"' in main
    assert 'if(id==="hollow_king"){entity.addEffect("speed",700,{amplifier:phase,showParticles:true})' in main
    assert 'hollow_king:["The Hollow King opens paired rifts.","Three cascading rifts now hunt the living."]' in main
    assert 'const count=phase>=3?3:phase>=2?2:1' in main
    assert 'const delay=20+i*9' in main
    assert 'marks.push({x:t.location.x+offset.x,y:t.location.y,z:t.location.z+offset.z})' in main
    assert 'const mark=marks[i],radius=phase>=3?3.6:3.2;const delay=20+i*9' in main
    assert 't.applyDamage(11+phase*3,{cause:"magic",damagingEntity:entity})' in main
    assert 't.addEffect("slowness",phase>=3?110:85,{amplifier:phase>=2?1:0,showParticles:false})' in main
    assert 't.addEffect("weakness",60,{amplifier:0,showParticles:false})' in main


def test_hollow_king_boss_signatures_exclude_players_and_owned_units():
    main = (BP / "scripts/main.js").read_text()
    assert 'if(t.id===entity.id||t.typeId==="minecraft:player"||t.hasTag("gb_owned"))return false;' in main
    assert 'if(t.id===bossId||t.typeId==="minecraft:player"||t.hasTag("gb_owned"))return false;' in main
    assert 'const victims=bossTargetsAt(dim,mark,entity.id,ownerId,radius)' in main
    assert 'if(e.hasTag("gb_boss")){bossPhase(e);if(getAdminSettings().bossSignatures)bossSignaturePulse(e,player);}' in main
