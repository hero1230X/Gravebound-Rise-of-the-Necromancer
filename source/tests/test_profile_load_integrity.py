"""Regression checks for preserving malformed player profiles instead of overwriting them."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_malformed_or_unreadable_profiles_are_quarantined_not_replaced():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = source[source.index("function quarantineProfile("):source.index("function saveProfile(")]
    assert "PROFILE_LOAD_FAILURES.add(id)" in body
    assert "JSON.parse(raw)" in body
    assert "profile root must be a JSON object" in body
    assert "return quarantineProfile(player,e)" in body
    assert "return quarantineProfile(player,\"profile dynamic property is not a string\")" in body
    assert "It has been preserved and will not be overwritten." in body


def test_profile_saves_are_blocked_while_original_data_is_quarantined():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = source[source.index("function saveProfile("):source.index("function snapshotProfileState(")]
    assert "PROFILE_LOAD_FAILURES.has(String(player?.id||\"unknown\"))" in body
    assert body.index("PROFILE_LOAD_FAILURES.has") < body.index("player.setDynamicProperty(PROFILE_KEY,encoded)")


def test_explicit_operator_reset_clears_quarantine_only_after_successful_save():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    line = next(x for x in source.splitlines() if "const fresh=freshProfile();const resetId=" in x)
    assert "PROFILE_LOAD_FAILURES.delete(resetId)" in line
    assert "if(!saveProfile(target,fresh))" in line
    assert "if(wasQuarantined)PROFILE_LOAD_FAILURES.add(resetId)" in line
    assert "PROFILE_LOAD_WARNED.delete(resetId)" in line
