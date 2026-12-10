"""Regression checks preventing free summons or catalysts on ledger failure."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _function_body(source: str, start: str, end: str) -> str:
    left = source.index(start)
    right = source.index(end, left)
    return source[left:right]


def test_summoning_aborts_and_refunds_when_profile_save_fails():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _function_body(source, "function spawnUnit(", "function applyImprint(")
    assert 'if(!saveProfile(player,p))throw new Error("The Soul Ledger could not save the binding.")' in body
    assert "e?.remove()" in body
    assert "refund(p,tx)" in body


def test_soul_core_is_not_created_before_ledger_commit():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _function_body(source, "function forgeSoulCore(", "function unitEvolutionStage(")
    assert body.index("if(!saveProfile(player,p))") < body.index('give(player,"gravebound:soul_core",1)')
    assert body.count("refund(p,tx)") >= 2
    assert "Soul Core forging was cancelled because the Soul Ledger could not save." in body
