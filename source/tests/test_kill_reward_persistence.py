"""Regression checks for fail-closed necromancer kill rewards."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _body(source: str, start: str, end: str) -> str:
    left = source.index(start)
    right = source.index(end, left)
    return source[left:right]


def test_failed_soul_reward_save_rolls_back_profile_before_retry_queueing():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _body(source, "function addSoul(", "function classifySoul(")
    assert "snapshotProfileState(p)" in body
    assert "const saved=updateRank(player,p);" in body
    failed = body.index("if(!saved){")
    rollback = body.index("restoreProfileState(p,profileBefore)", failed)
    assert failed < rollback < body.index("return false;", rollback)
    assert body.index("if(!saved)") < body.index('particle(effectDim,"soul_mote"')
    assert "profile state rolled back for safe retry" in body


def test_rank_advancement_message_is_not_sent_before_profile_commit():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _body(source, "function updateRank(", "function qualityFor(")
    assert body.index("const saved=saveProfile(player,p);") < body.index("if(saved&&gained>0){try{say(")
    assert "return saved;" in body


def test_post_commit_notifications_and_visuals_cannot_turn_a_saved_reward_into_a_retry():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    rank = _body(source, "function updateRank(", "function qualityFor(")
    soul = _body(source, "function addSoul(", "function classifySoul(")
    assert "if(saved&&gained>0){try{say(" in rank
    assert "rank-up notification failed after commit" in rank
    commit = soul.index("const saved=updateRank(player,p);")
    effects = soul.index("try{", soul.index("if(!saved){"))
    assert commit < effects
    assert "soul reward effects failed after commit" in soul
    assert soul.index("return true;", effects) > effects
    grant = _body(source, "function grantNecromancerKillProgress(", "function recordUnitKill(")
    assert "bloodcraft reward effect failed after commit" in grant
    assert grant.index("if(!saved){credit.amount=rewardAmount;return false;}") < grant.index("player.addEffect(")
    assert "return true;" in grant



def test_all_profile_dependent_reward_follow_up_is_read_before_the_commit():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    grant = _body(source, "function grantNecromancerKillProgress(", "function recordUnitKill(")
    assert grant.index("const profile=getProfile(player);") < grant.index("const saved=addSoul(")
    assert grant.index("const bloodcraftLevel=") < grant.index("const saved=addSoul(")
    assert "if(bloodcraftLevel>0){try{player.addEffect(" in grant
    assert "return true;" in grant



def test_online_unit_death_save_failure_queues_idempotent_roster_and_archive_retries():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    death = _body(source, "world.afterEvents.entityDie.subscribe(", "world.afterEvents.playerSpawn.subscribe(")
    assert "if(!saveProfile(player,profile)){" in death
    failure = death.index("if(!saveProfile(player,profile)){")
    assert death.index("queueOfflineRosterRemoval(owner,key);", failure) > failure
    assert death.index("queueOfflineFallenArchive(owner,archive);", failure) > failure
    assert death.index("queueOfflineRosterRemoval(owner,key);", failure) < death.index("say(player,archive.name+", failure)
    helpers = _body(source, "function queueOfflineFallenArchive(", "function ownerEntityPurgeProperty(")
    assert "if(!pending.some(x=>x?.key===entry.key))pending.push(entry)" in helpers
    roster = _body(source, "function queueOfflineRosterRemoval(", "function pendingNecromancerKillCreditProperty(")
    assert "if(!pending.includes(key))pending.push(key)" in roster
