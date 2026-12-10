"""Regression checks for idempotent offline kill-credit acknowledgements."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _body(source: str, start: str, end: str) -> str:
    left = source.index(start)
    right = source.index(end, left)
    return source[left:right]


def test_offline_reward_ack_is_committed_with_the_profile_reward():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    add_soul = _body(source, "function addSoul(", "function classifySoul(")
    assert add_soul.index("p.offlineKillCreditAck[kind]=") < add_soul.index("const saved=updateRank(player,p);")
    assert add_soul.index("const saved=updateRank(player,p);") < add_soul.index("if(!saved){")
    assert "restoreProfileState(p,profileBefore);" in add_soul


def test_failed_world_queue_cleanup_cannot_repay_an_already_acknowledged_credit():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _body(source, "function applyOfflineNecromancerKillCredits(", "function applyOfflineRosterRemovals(")
    assert "const amount=Math.max(0,total-acknowledged);" in body
    assert 'addSoul(player,kind,amount,"owned_undead:offline",null,null,{kind,total})' in body
    assert "world.setDynamicProperty(id,JSON.stringify(profile.offlineKillCreditAck))" in body
    assert body.index("if(!addSoul(") < body.index("world.setDynamicProperty(id,JSON.stringify(profile.offlineKillCreditAck))")
