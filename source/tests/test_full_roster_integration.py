import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BP = ROOT / "src" / "BP"
RP = ROOT / "src" / "RP"
MAIN = (BP / "scripts" / "main.js").read_text(encoding="utf-8")


def section(start, end):
    a = MAIN.index(start)
    b = MAIN.index(end, a + len(start))
    return MAIN[a:b]


def ids_in(start, end):
    return re.findall(r'\bid:"([a-z_]+)"', section(start, end))


def test_full_roster_has_24_unique_registered_undead_and_matching_assets():
    summons = ids_in("const SUMMONS = [", "const UNIQUE = [")
    unique = ids_in("const UNIQUE = [", "const BOSSES = [")
    bosses = ids_in("const BOSSES = [", "const SOUL_RESONANCES = [")
    roster = summons + unique + bosses
    assert len(summons) == 19
    assert len(unique) == 2
    assert len(bosses) == 3
    assert len(roster) == 24
    assert len(set(roster)) == 24
    assert {p.stem for p in (BP / "entities").glob("*.json")} == set(roster)
    assert {p.name.removesuffix(".entity.json") for p in (RP / "entity").glob("*.entity.json")} == set(roster)
    owned = section("const GRAVEBOUND_OWNABLE_ENTITY_IDS=new Set([", "]);\\nfunction syncOwnedUnitFollowBehavior")
    owned_ids = set(re.findall(r'"gravebound:([a-z_]+)"', owned))
    assert owned_ids == set(roster)


def test_grimemore_and_exotic_acquisition_contracts_remain_distinct():
    exotics = section("const EXOTIC_SUMMONS =", "const EXOTIC_ENCOUNTER_RULES =")
    assert '"ashen_revenant","void_revenant","soul_devourer"' in exotics
    # Crypt Stalker is intentionally a normal Rank 2/Ritual 2 Grimemore recruit.
    assert "crypt_stalker" not in exotics
    assert "EXOTIC_SUMMONS.has(id)&&!(p.exoticDiscoveries||[]).includes(id)" in MAIN
    assert "recordExoticEncounterDiscovery(dead,killer)" in MAIN
    assert "applyOfflineExoticDiscoveries(player,p)" in MAIN


def test_owned_and_projectile_kills_credit_owner_and_check_profile_save_result():
    resolver = section("function resolveDamageSourceEntity(", "function buildNecromancerKillCredit(")
    grant = section("function grantNecromancerKillProgress(", "function recordUnitKill(")
    record = section("function recordUnitKill(", "function createUnitChronicleEntry(")
    assert 'source?.getComponent("minecraft:projectile")' in resolver
    assert "projectile?.owner" in resolver
    assert "const saved=addSoul(" in grant
    assert "if(!saved)return false;" in grant
    assert "killer?.hasTag?.(\"gb_owned\")" in record
    assert 'killer.getDynamicProperty("gravebound:owner")' in record
    assert "queueOfflineNecromancerKillCredit(ownerId,credit)" in record


def test_player_kill_save_failure_is_queued_for_retry():
    death_handler = section("world.afterEvents.entityDie.subscribe(event=>{", "world.afterEvents.playerSpawn.subscribe(event=>{")
    assert "if(!grantNecromancerKillProgress(killer,credit))queueOfflineNecromancerKillCredit(killer.id,credit);" in death_handler


def test_offline_multi_soul_queue_acknowledges_each_saved_kind_before_advancing():
    update_rank = section("function updateRank(", "function qualityFor(")
    add_soul = section("function addSoul(", "function classifySoul(")
    apply_queue = section("function applyOfflineNecromancerKillCredits(", "function applyOfflineRosterRemovals(")
    assert "return saveProfile(player,p);" in update_rank
    assert "const saved=updateRank(player,p);" in add_soul
    assert "return saved;" in add_soul
    assert apply_queue.index("if(!grantNecromancerKillProgress") < apply_queue.index("delete pending[kind]")
    assert apply_queue.index("delete pending[kind]") < apply_queue.index("world.setDynamicProperty(id,remaining?")
    assert "return applied;" in apply_queue


def test_capacity_and_boss_slot_rules_are_separate_and_enforced():
    spawn = section("function spawnUnit(", "function applyImprint(")
    assert "if(temp&&temps>=4)" in spawn
    assert "if(boss&&bosses>=1)" in spawn
    assert "if(!temp&&!boss&&regular>=20)" in spawn
    assert "altarRite&&!nearbyBlock(player,\"gravebound:soul_altar\",6)" in spawn
