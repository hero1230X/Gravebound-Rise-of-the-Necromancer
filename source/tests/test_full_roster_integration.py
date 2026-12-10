import json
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
    owned = section("const GRAVEBOUND_OWNABLE_ENTITY_IDS=new Set([", "]);\nfunction syncOwnedUnitFollowBehavior")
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
    assert "for(const candidate of [source,projectile])" in resolver
    assert "component?.owner?.isValid" in resolver
    assert "const saved=addSoul(" in grant
    assert "if(!saved){credit.amount=rewardAmount;return false;}" in grant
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
    assert "const saved=saveProfile(player,p);" in update_rank
    assert "return saved;" in update_rank
    assert "const saved=updateRank(player,p);" in add_soul
    assert "restoreProfileState(p,profileBefore);" in add_soul
    assert "return true;" in add_soul
    assert 'if(offlineReceipt&&offlineReceipt.kind===kind' in add_soul
    assert 'p.offlineKillCreditAck[kind]=Math.max(0,offlineReceipt.total);' in add_soul
    assert apply_queue.index('if(!addSoul(player,kind,amount,"owned_undead:offline",null,null,{kind,total},true))') < apply_queue.index("world.setDynamicProperty(id,JSON.stringify(profile.offlineKillCreditAck))")
    assert "const amount=Math.max(0,total-acknowledged);" in apply_queue
    assert "return applied;" in apply_queue


def test_capacity_and_boss_slot_rules_are_separate_and_enforced():
    spawn = section("function spawnUnit(", "function applyImprint(")
    assert "if(temp&&temps>=4)" in spawn
    assert "if(boss&&bosses>=1)" in spawn
    assert "if(!temp&&!boss&&regular>=20)" in spawn
    assert "altarRite&&!nearbyBlock(player,\"gravebound:soul_altar\",6)" in spawn


def test_every_entity_has_doctrine_groups_and_new_render_work_is_incremental():
    roles = {
        "skeletal_thrall": "vanguard", "bone_archer": "artillery",
        "grave_knight": "vanguard", "wraith": "artillery",
        "crypt_guardian": "bulwark", "crypt_stalker": "skirmisher",
        "death_knight": "vanguard", "soul_colossus": "bulwark",
        "dread_cavalier": "vanguard", "grave_lancer": "skirmisher",
        "grave_arcanist": "hexer", "soulweaver": "support",
        "soul_reaver": "skirmisher", "crypt_chariot": "artillery",
        "plague_hierophant": "hexer", "archlich": "hexer",
        "eclipse_abomination": "hexer", "grave_seraph": "support",
        "crypt_king": "bulwark", "hollow_king": "hexer",
        "abyssal_colossus": "hexer", "ashen_revenant": "bulwark",
        "void_revenant": "skirmisher", "soul_devourer": "vanguard",
    }
    doctrine_pairs = {
        "vanguard": (("ravager", 10, 30), ("oathbreaker", 11, 31)),
        "bulwark": (("bastion", 12, 32), ("grave_sentinel", 13, 33)),
        "skirmisher": (("veil_stalker", 14, 34), ("riftblade", 15, 35)),
        "artillery": (("soul_sniper", 16, 36), ("bone_ballista", 17, 37)),
        "support": (("grave_cantor", 18, 38), ("soul_shepherd", 19, 39)),
        "hexer": (("harbinger", 20, 40), ("plague_oracle", 21, 41)),
    }
    role_function = section("function legionCombatRole(", "function legionHealthRatio(")
    for token in (
        'if(["crypt_guardian","soul_colossus","crypt_king","ashen_revenant"].includes(id))return "bulwark";',
        'if(id==="soul_devourer")return "vanguard";',
        'if(id==="bone_archer")return "artillery";',
        'if(id==="grave_arcanist")return "hexer";',
        'if(id==="soulweaver")return "support";',
        'if(id==="grave_lancer"||id==="soul_reaver")return "skirmisher";',
        'if(id==="crypt_chariot")return "artillery";',
        'if(id==="plague_hierophant"||id==="archlich")return "hexer";',
        'if(id==="grave_seraph")return "support";',
        'if(id==="wraith")return "artillery";',
        'if(["crypt_stalker","void_revenant"].includes(id))return "skirmisher";',
        'if(["eclipse_abomination","hollow_king","abyssal_colossus"].includes(id))return "hexer";',
        'return "vanguard";',
    ):
        assert token in role_function
    assert set(roles)=={p.stem for p in (BP/"entities").glob("*.json")}
    for unit,role in roles.items():
        entity=json.loads((BP/"entities"/f"{unit}.json").read_text(encoding="utf-8"))["minecraft:entity"]
        client=json.loads((RP/"entity"/f"{unit}.entity.json").read_text(encoding="utf-8"))["minecraft:client_entity"]["description"]
        groups,events=entity["component_groups"],entity["events"]
        expected=set()
        for doctrine,champion_variant,legendary_variant in doctrine_pairs[role]:
            expected.update((f"gravebound:champion_{doctrine}",f"gravebound:legendary_{doctrine}"))
            champion=groups[f"gravebound:champion_{doctrine}"]
            legendary=groups[f"gravebound:legendary_{doctrine}"]
            variant_key="minecraft:mark_variant" if unit=="skeletal_thrall" else "minecraft:variant"
            assert champion[variant_key]["value"]==champion_variant,unit
            assert legendary[variant_key]["value"]==legendary_variant,unit
            assert f"gravebound:appearance_champion_{doctrine}" in events,unit
            assert f"gravebound:appearance_legendary_{doctrine}" in events,unit
        actual={name for name in groups if re.match(r"gravebound:(champion|legendary)_",name)}
        legacy={
            "gravebound:champion_harbinger","gravebound:legendary_harbinger",
            "gravebound:champion_plague_oracle","gravebound:legendary_plague_oracle",
        } if unit=="soul_devourer" else set()
        assert actual==expected|legacy,(unit,sorted(actual-expected))
        if unit=="skeletal_thrall":
            assert set(client["geometry"])=={f"bone_guard_{stage}" for stage in ("common","advanced","elite","champion","legendary")}
        else:
            assert not client.get("geometry"),unit


def test_grimoire_uses_current_approved_undead_display_names():
    assert 'name:"Bone Guard"' in MAIN
    assert 'name:"Ossuary Hunter"' in MAIN
    assert 'name:"Tombbound Colossus"' in MAIN
    assert 'name:"Skeletal Thrall"' not in MAIN
    assert 'name:"Crypt Stalker"' not in MAIN
    assert 'name:"Crypt Guardian"' not in MAIN
