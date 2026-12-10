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
    assert 'addSoul(player,kind,amount,"owned_undead:offline",null,null,{kind,total},true)' in body
    assert "world.setDynamicProperty(id,JSON.stringify(profile.offlineKillCreditAck))" in body
    assert body.index("if(!addSoul(") < body.index("world.setDynamicProperty(id,JSON.stringify(profile.offlineKillCreditAck))")


def test_offline_credit_preserves_kill_time_siphon_multiplier():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    grant = _body(source, "function grantNecromancerKillProgress(", "function recordUnitKill(")
    add_soul = _body(source, "function addSoul(", "function classifySoul(")
    offline = _body(source, "function applyOfflineNecromancerKillCredits(", "function applyOfflineRosterRemovals(")
    assert 'const siphonActive=Number(player.getDynamicProperty("gravebound:siphon_until")||0)>Date.now();' in grant
    assert "const rewardAmount=Math.max(1,Math.floor(Number(credit.amount)||1))*(siphonActive?2:1);" in grant
    assert "credit.amount=rewardAmount" in grant
    assert "null,true" in grant
    assert "offlineReceipt=null,skipSiphon=false" in add_soul
    assert "const rewardCount=requestedAmount*(active&&!skipSiphon?2:1);" in add_soul
    assert 'addSoul(player,kind,amount,"owned_undead:offline",null,null,{kind,total},true)' in offline


def test_large_offline_soul_batches_keep_reward_totals_but_bound_journal_work():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _body(source, "function addSoul(", "function classifySoul(")
    assert "const requestedAmount=Math.floor(Number(amount));" in body
    assert "requestedAmount>100000" in body
    assert "const rewardCount=requestedAmount*(active&&!skipSiphon?2:1);" in body
    assert "const recordCount=Math.min(120,rewardCount);" in body
    assert "if(rewardCount>=120)p.soulRecords=[];" in body
    assert "p.souls[kind]=(p.souls[kind]||0)+rewardCount;" in body
    assert "p.xp+=rewardCount*" in body
    assert "for(let i=0;i<recordCount;i++)" in body


def test_loaded_soul_and_school_balances_are_normalized_to_finite_integers():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _body(source, "function getProfile(player){", "function saveProfile(")
    assert "for(const kind of SOUL_KEYS)" in body
    assert "Number.isFinite(count)" in body
    assert "Math.floor(count)" in body
    assert "for(const school of Object.keys(base.schools))" in body
    assert "Number.isFinite(level)" in body
    assert "Math.floor(level)" in body
