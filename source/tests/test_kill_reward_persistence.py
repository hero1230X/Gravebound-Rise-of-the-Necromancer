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
    assert body.index("const saved=saveProfile(player,p);") < body.index("if(saved&&gained>0)say(")
    assert "return saved;" in body
