"""Regression checks for retry-safe exotic discovery persistence."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _body(source: str, start: str, end: str) -> str:
    left = source.index(start)
    right = source.index(end, left)
    return source[left:right]


def test_online_exotic_discovery_rolls_back_before_queueing_failed_save():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _body(source, "function recordExoticEncounterDiscovery(", "function resolveDamageSourceEntity(")
    assert "snapshotProfileState(profile)" in body
    failed = body.index("if(!saveProfile(player,profile)){")
    rollback = body.index("restoreProfileState(profile,profileBefore)", failed)
    assert failed < rollback < body.index("queueOfflineExoticDiscovery(ownerId,id)", rollback)
    assert "return false;" in body


def test_offline_exotic_discovery_rolls_back_failed_save_and_retains_queue():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _body(source, "function applyOfflineExoticDiscoveries(", "function applyOfflineNecromancerKillCredits(")
    assert "snapshotProfileState(profile)" in body
    failed = body.index("if(added.length&&!saveProfile(player,profile)){")
    rollback = body.index("restoreProfileState(profile,profileBefore)", failed)
    assert failed < rollback < body.index("return 0;", rollback)
    assert body.index("world.setDynamicProperty(property,undefined)") > body.index("if(added.length&&!saveProfile(player,profile))")
