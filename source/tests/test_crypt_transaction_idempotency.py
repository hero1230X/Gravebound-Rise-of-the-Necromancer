"""Regression tests for idempotent crypt encounters and reward persistence."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _body(source: str, start: str, end: str) -> str:
    left = source.index(start)
    right = source.index(end, left)
    return source[left:right]


def test_soulkeeper_interaction_reconciles_existing_site_guardian_before_spawning():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _body(source, "function handleSoulfallAltarInteraction(", "world.afterEvents.playerInteractWithBlock.subscribe")
    assert 'tags:["gb_crypt_keybearer"]' in body
    assert 'entity.typeId==="gravebound:soul_devourer"' in body
    assert 'entity.getDynamicProperty("gravebound:crypt_site_id")' in body
    assert body.index("if(existing)") < body.index("const soulkeeper=spawnCryptEntity(")
    assert "site.soulkeeperSummoned=true" in body


def test_crypt_warden_spawn_reconciles_existing_warden_by_site_id():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _body(source, "function spawnCryptWarden(", "function generateNaturalCryptAt(")
    assert 'tags:["gb_crypt_warden"]' in body
    assert 'entity.getDynamicProperty("gravebound:crypt_site_id")' in body
    assert body.index("if(existing)") < body.index("const entity=spawnCryptEntity(")
    assert "prevents duplicate spawns" in body


def test_crypt_completion_must_persist_before_chest_or_player_rewards():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _body(source, "function completeCryptSite(", "function nearestPlayerInDimensionSafe(")
    assert body.index("if(!saveCryptLedger(ledger))") < body.index("fillCryptLootChest(dead.dimension,site)")
    assert "crypt completion cancelled because the site ledger could not be saved" in body
    assert "return false;" in body
    assert body.index("site.lootFilled=fillCryptLootChest") < body.index("const party=world.getAllPlayers()")


def test_partially_configured_crypt_entity_is_removed_when_setup_fails():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _body(source, "function spawnCryptEntity(", "function spawnCryptDefenders(")
    assert "let entity=null;" in body
    assert "entity=dimension.spawnEntity(" in body
    assert "try{entity?.remove();}catch{}" in body
