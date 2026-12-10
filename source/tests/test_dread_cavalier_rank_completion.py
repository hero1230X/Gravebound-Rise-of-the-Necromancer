"""Dread Cavalier rank completion and shared owned-kill progression regressions."""
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BP = ROOT / "src" / "BP"
RP = ROOT / "src" / "RP"
MAIN = (BP / "scripts" / "main.js").read_text()


def read(path):
    return json.loads(path.read_text())


def test_dread_cavalier_grimemore_summon_and_ownership():
    assert re.search(
        r'id:"dread_cavalier",name:"Dread Cavalier",mana:110,rank:2,ritual:2,souls:\{warrior:5,beast:4,ancient:2\}',
        MAIN,
    )
    assert '"gravebound:dread_cavalier"' in MAIN
    entity = read(BP / "entities" / "dread_cavalier.json")["minecraft:entity"]
    assert entity["description"]["identifier"] == "gravebound:dread_cavalier"
    assert entity["components"]["minecraft:type_family"]["family"] == [
        "gravebound", "undead", "gravebound_allied"
    ]
    assert "gravebound:follow_owner" in entity["component_groups"]
    assert "gravebound:enable_follow_owner" in entity["events"]
    assert "gravebound:disable_follow_owner" in entity["events"]


def test_dread_cavalier_rank_and_doctrine_stats():
    entity = read(BP / "entities" / "dread_cavalier.json")["minecraft:entity"]
    groups = entity["component_groups"]
    expected = {
        "base": (186, 23, 0.31, 0),
        "gravebound:elite": (238, 26, 0.3224, 1),
        "gravebound:champion": (307, 31, 0.3348, 2),
        "gravebound:legendary": (391, 36, 0.3472, 3),
        "gravebound:champion_ravager": (324, 31, 0.259, 10),
        "gravebound:champion_oathbreaker": (324, 31, 0.259, 11),
        "gravebound:legendary_ravager": (436, 38, 0.274, 30),
        "gravebound:legendary_oathbreaker": (436, 38, 0.274, 31),
    }
    for name, (health, attack, speed, variant) in expected.items():
        group = entity["components"] if name == "base" else groups[name]
        assert group["minecraft:health"]["value"] == health
        assert group["minecraft:attack"]["damage"] == attack
        assert math.isclose(group["minecraft:movement"]["value"], speed, rel_tol=1e-9, abs_tol=1e-9)
        assert group.get("minecraft:variant", group.get("minecraft:mark_variant"))["value"] == variant


def test_dread_cavalier_signature_pulse_scales_by_rank():
    assert 'else if(id==="dread_cavalier")' in MAIN
    assert "hostileNear(entity,8).slice(0,4)" in MAIN
    assert 't.applyDamage(Math.round(8*scale),{cause:"entityAttack",damagingEntity:entity})' in MAIN
    assert 't.addEffect("slowness",55,{amplifier:0,showParticles:false})' in MAIN
    assert 'hostileNear(entity,legendary?12:10).slice(0,legendary?8:6)' in MAIN
    assert 'Math.round((legendary?18:14)*scale)' in MAIN
    assert 'entity.addEffect("speed",100,{amplifier:legendary?3:2,showParticles:false})' in MAIN


def test_player_and_owned_undead_kills_share_one_necromancer_reward_path():
    assert "function resolveDamageSourceEntity(source,projectile)" in MAIN
    assert 'candidate?.getComponent("minecraft:projectile")' in MAIN
    assert "function buildNecromancerKillCredit(dead)" in MAIN
    assert "const kind=classifySoul(dead);" in MAIN
    assert 'function grantNecromancerKillProgress(player,credit)' in MAIN
    assert "addSoul(player,credit.kind,rewardAmount,credit.source,credit.origin,credit.dimension,null,true)" in MAIN
    assert "const killer=resolveDamageSourceEntity(event.damageSource?.damagingEntity,event.damageSource?.damagingProjectile)" in MAIN
    assert "const credit=buildNecromancerKillCredit(dead);" in MAIN
    assert "if(!grantNecromancerKillProgress(killer,credit))queueOfflineNecromancerKillCredit(killer.id,credit);" in MAIN
    assert "if(!ownerPlayer||!grantNecromancerKillProgress(ownerPlayer,credit))queueOfflineNecromancerKillCredit(ownerId,credit)" in MAIN
    assert "if(!isPermanentLegionEntity(killer))return;" in MAIN


def test_owned_kills_by_offline_owner_are_queued_and_restored():
    assert "function pendingNecromancerKillCreditProperty(owner)" in MAIN
    assert "function queueOfflineNecromancerKillCredit(owner,credit)" in MAIN
    assert "function applyOfflineNecromancerKillCredits(player)" in MAIN
    assert "applyOfflineNecromancerKillCredits(player);" in MAIN
