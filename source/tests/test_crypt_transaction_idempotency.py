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


def test_crypt_completion_persists_reward_recipients_before_chest_or_player_rewards():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _body(source, "function completeCryptSite(", "function nearestPlayerInDimensionSafe(")
    assert "site.rewardPending=Array.from(new Set(" in body
    assert body.index("site.rewardPending=Array.from") < body.index("if(!saveCryptLedger(ledger))")
    assert body.index("if(!saveCryptLedger(ledger))") < body.index("fillCryptLootChest(dead.dimension,site)")
    assert "crypt completion cancelled because its reward queue could not be saved" in body
    assert "processPendingCryptCompletionRewards(player)" in body
    assert "if(!site.lootFilled)give(player" not in source


def test_crypt_rewards_are_profile_receipted_and_retryable_after_rejoin():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    grant = _body(source, "function grantCryptCompletionReward(", "function processPendingCryptCompletionRewards(")
    pending = _body(source, "function processPendingCryptCompletionRewards(", "function completeCryptSite(")
    spawn = _body(source, "world.afterEvents.playerSpawn.subscribe(event=>{", "function focusUntilProperty(")
    assert "profile.cryptRewardClaims.includes(site.id)" in grant
    assert "profile.cryptRewardClaims.push(site.id)" in grant
    assert "if(!updateRank(player,profile))" in grant
    assert "restoreProfileState(profile,profileBefore)" in grant
    assert pending.index("if(!grantCryptCompletionReward(player,site))continue;") < pending.index("site.rewardPending=site.rewardPending.filter")
    assert "processPendingCryptCompletionRewards(player)" in spawn
    prune = _body(source, "function saveCryptLedger(", "function ensureCryptLedgerCapacity(")
    assert "x.cleared&&!(Array.isArray(x.rewardPending)&&x.rewardPending.length)" in prune


def test_partially_configured_crypt_entity_is_removed_when_setup_fails():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _body(source, "function spawnCryptEntity(", "function spawnCryptDefenders(")
    assert "let entity=null;" in body
    assert "entity=dimension.spawnEntity(" in body
    assert "try{entity?.remove();}catch{}" in body

def test_corrupt_world_crypt_ledger_is_quarantined_not_replaced_with_empty_state():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _body(source, "function getCryptLedger(", "function cryptNear(")
    assert "if(CRYPT_LEDGER_QUARANTINED)return null;" in body
    assert "if(raw===undefined)return {version:1,sites:[]};" in body
    assert "data.sites.filter" not in body
    assert "CRYPT_LEDGER_QUARANTINED=true;" in body
    assert "return null;" in body


def test_quarantined_crypt_ledger_blocks_writes_and_verifies_readback():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _body(source, "function saveCryptLedger(", "function ensureCryptLedgerCapacity(")
    assert "if(CRYPT_LEDGER_QUARANTINED||!ledger||!Array.isArray(ledger.sites))return false;" in body
    assert "world.getDynamicProperty(CRYPT_LEDGER_KEY)!==encoded" in body
    assert "CRYPT_LEDGER_QUARANTINED=true;" in body


def test_crypt_reward_and_world_mutation_paths_fail_closed_on_quarantined_ledger():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    checks = [
        ("function recordExoticEncounterDiscovery(", "function ", "const ledger=getCryptLedger();if(!ledger)return false;"),
        ("function handleSoulfallAltarInteraction(", "world.afterEvents.playerInteractWithBlock.subscribe", "if(!ledger){say(player,"),
        ("function spawnCryptWarden(", "function generateNaturalCryptAt(", "if(!ledger)return false;"),
        ("function generateNaturalCryptAt(", "function tryGenerateCryptNearPlayer(", "if(!ledger)return null;"),
        ("function handleCryptGateInteraction(", "function dropCryptKey(", "if(!ledger){say(player,"),
        ("function dropCryptKey(", "function fillCryptLootChest(", "if(!ledger)return;"),
        ("function completeCryptSite(", "function nearestPlayerInDimensionSafe(", "if(!ledger)return false;"),
        ("function updateCryptEncounters(", "function updateCryptDiscoveries(", "if(!ledger)return;"),
        ("function updateCryptDiscoveries(", "function ", "if(!ledger||!ledger.sites.length)return;"),
    ]
    for start, end, expected in checks:
        left = source.index(start)
        right = source.index(end, left + len(start))
        assert expected in source[left:right], (start, expected)

def test_crypt_gate_restores_blocks_when_ledger_commit_fails():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _body(source, "function handleCryptGateInteraction(", "function dropCryptKey(")
    assert body.index("takeItem(player,\"gravebound:grave_key\",1)") < body.index("block.setType(\"minecraft:air\")")
    assert body.index("site.vaultUnlocked=true;") < body.index("if(!saveCryptLedger(ledger))")
    failure = body[body.index("if(!saveCryptLedger(ledger))"):]
    assert "site.vaultUnlocked=false;" in failure
    assert "entry.block.setType(entry.typeId)" in failure
    assert "the key was consumed to avoid a possible duplicate" in failure


def test_crypt_key_claim_is_saved_before_physical_key_delivery():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _body(source, "function dropCryptKey(", "function fillCryptLootChest(")
    assert body.index("site.keyDropped=true;") < body.index("if(!saveCryptLedger(ledger))")
    assert body.index("if(!saveCryptLedger(ledger))") < body.index('give(recipient,"gravebound:grave_key",1)')
    assert "if(!give(recipient,\"gravebound:grave_key\",1))" in body

def test_crypt_ledger_pruning_uses_candidate_copy_until_commit_succeeds():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _body(source, "function saveCryptLedger(", "function ensureCryptLedgerCapacity(")
    assert "const candidate=ledger.sites.slice();" in body
    assert "candidate.splice(candidate.indexOf(oldest),1);" in body
    assert "ledger.sites=candidate;" in body
    assert body.index("world.getDynamicProperty(CRYPT_LEDGER_KEY)!==encoded") < body.index("ledger.sites=candidate;")
    assert "ledger.sites.splice(" not in body

def test_unlocked_crypt_record_can_reopen_gate_after_interrupted_physical_restore():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _body(source, "function handleCryptGateInteraction(", "function dropCryptKey(")
    assert "const site=ledger.sites.find(x=>!x.cleared&&x.dimension===player.dimension.id" in body
    assert "if(site.vaultUnlocked)" in body
    recovery = body[body.index("if(site.vaultUnlocked)"):body.index("if(countItem(player,\"gravebound:grave_key\")<1)")]
    assert 'setType("minecraft:air")' in recovery
    assert "spawnCryptWarden(site)" in recovery
