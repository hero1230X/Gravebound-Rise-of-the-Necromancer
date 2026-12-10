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
    assert "restoreProfileState(p,profileBefore)" in body


def test_soul_core_is_not_created_before_ledger_commit():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _function_body(source, "function forgeSoulCore(", "function unitEvolutionStage(")
    assert body.index("if(!saveProfile(player,p))") < body.index('give(player,"gravebound:soul_core",1)')
    assert body.count("refund(p,tx)") >= 2
    assert "Soul Core forging was cancelled because the Soul Ledger could not save." in body


def test_evolution_and_resonance_abort_failed_profile_commits():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    evolution = _function_body(source, "function evolveUnit(", "function evolveNearest(")
    resonance = _function_body(source, "function forgeResonance(", "function openSchools(")
    assert 'if(!saveProfile(player,p))throw new Error("The Soul Ledger could not save this ascension.")' in evolution
    assert 'if(!saveProfile(player,p))throw new Error("The Soul Ledger could not save this resonance.")' in resonance
    assert "restoreProfileState(p,profileBefore)" in evolution
    assert "restoreProfileState(p,profileBefore)" in resonance


def test_lichdom_and_gravework_roll_back_when_ledger_cannot_commit():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    lichdom = _function_body(source, "function openLichdom(", "function buildStructure(")
    structure = _function_body(source, "function buildStructure(", "function openStructures(")
    assert "if(!saveProfile(player,p))" in lichdom
    assert 'give(player,"gravebound:lich_crown",1)' in lichdom
    assert 'if(!saveProfile(player,p))throw new Error("The Soul Ledger could not save this gravework.")' in structure
    assert "for(const entity of spawned){try{entity.remove();}catch{}}" in structure
    assert "restoreProfileState(p,profileBefore)" in structure


def test_raise_fallen_commits_cooldown_before_temporary_entity_spawn():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    spawn = _function_body(source, "function spawnUnit(", "function applyImprint(")
    cast = _function_body(source, "function castSpell(", "function openSpellCodex(")
    assert spawn.index("if(!pos)throw") < spawn.index("if(opts.cooldownSpell&&!spellCooldownReady(player,opts.cooldownSpell,true))")
    assert spawn.index("if(opts.cooldownSpell&&!spellCooldownReady(player,opts.cooldownSpell,true))") < spawn.index("spawnEntity(`gravebound:${id}`,pos)")
    raise_branch = cast[cast.index('if(id==="raise_fallen")'):cast.index("const targeted=")]
    assert "{temp:true,cooldownSpell:spell}" in raise_branch
    assert "spellCooldownReady(player,spell,true)" not in raise_branch

def test_spell_effects_do_not_run_when_mana_debit_or_cooldown_commit_fails():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _function_body(source, "function castSpell(", "function openSpellCodex(")
    assert body.index("p.mana-=spell.mana;") < body.index("if(!saveProfile(player,p))")
    assert body.index("if(!saveProfile(player,p))") < body.index("if(!spellCooldownReady(player,spell,true))")
    assert body.index("if(!spellCooldownReady(player,spell,true))") < body.index('const dim=player.dimension,origin=')
    assert "The Soul Ledger could not save the mana cost. The spell was cancelled." in body
    assert "The spell cooldown could not be secured. The cast was cancelled." in source


def test_corrupt_spell_timer_data_fails_closed_without_overwriting_it():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    cooldown = _function_body(source, "function spellCooldownReady(", "function castSpell(")
    assert 'if(typeof raw!=="string")throw new Error("spell timer property is not a string")' in cooldown
    assert "timers=JSON.parse(raw)" in cooldown
    assert "Array.isArray(timers)" in cooldown
    assert "the saved timer data was not overwritten." in cooldown
    assert cooldown.index("spell timer data is invalid") < cooldown.index("if(commit){")

def test_partial_spell_effect_failure_never_refunds_a_committed_cost():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _function_body(source, "function castSpell(", "function openSpellCodex(")
    catch = body[body.index("}catch(e){", body.index('const dim=player.dimension,origin=')):]
    assert "p.mana=" not in catch
    assert "saveProfile(player,p)" not in catch
    assert "No refund was issued because partial effects may already have occurred" in catch
    cooldown = _function_body(source, "function spellCooldownReady(", "function castSpell(")
    assert "spell cooldown read-back mismatch" in cooldown
    assert "return false;" in cooldown

def test_army_loot_withdrawal_commits_reduced_balance_before_item_delivery():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _function_body(source, "function collectArmyLoot(", "function updateHuntingSquads(")
    assert "snapshotProfileState(p)" in body
    assert body.index("if(!saveProfile(player,p)){") < body.index("inventory.addItem(")
    failed = body.index("if(!saveProfile(player,p)){")
    assert body.index("restoreProfileState(p,profileBefore)", failed) < body.index("return openArmyLootChest(player);", failed)
    assert "const capacity=Math.max(0,slot.maxAmount-slot.amount)" in body
    assert "if(!planned.length)" in body
    assert "player.dimension.spawnItem(overflow,player.location)" in body
    assert body.index("if(!saveProfile(player,p)){") < body.index("let delivered=0;")


def test_hunting_drop_deposit_commits_only_after_verified_physical_cleanup():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _function_body(source, "function depositHuntDrops(", "function openCommands(")
    assert "snapshotProfileState(p)" in body
    cleanup = body.index("entry.item.remove()")
    credit = body.index("stored.count=Math.min(9999")
    commit = body.index("if(!saveProfile(player,p)){")
    assert cleanup < credit < commit
    assert body.index("entry.stack.amount=remaining") < credit
    failed = body.index("if(!saveProfile(player,p)){")
    assert "restoreProfileState(p,profileBefore)" in body[failed:]
    assert "restorePhysical(entry)" in body[failed:]
    assert "The physical hunting drops were restored." in body


def test_school_mastery_spends_points_only_after_a_successful_profile_commit():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _function_body(source, "function openSchools(", "function openRitualUpgradeReview(")
    assert "snapshotProfileState(q)" in body
    assert body.index("q.schoolPoints--;") < body.index("if(!saveProfile(player,q))")
    assert body.index("if(!saveProfile(player,q))") < body.index("say(player,`${SCHOOLS[key]} mastery is now")
    assert "restoreProfileState(q,profileBefore)" in body


def test_hunting_preys_are_snapshotted_before_owner_marking_and_cache_is_bounded():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    update = _function_body(source, "function updateHuntingSquads(){", "function snapshotHuntDrops(")
    assert update.index("snapshotHuntDrops(target)") < update.index('target.setDynamicProperty("gravebound:hunt_owner"')
    snapshot = _function_body(source, "function snapshotHuntDrops(", "function depositHuntDrops(")
    assert "HUNT_DROP_SNAPSHOTS.size>256" in snapshot
    assert "return true;" in snapshot and "return false;" in snapshot


def test_hunting_kill_loot_requires_a_fresh_owner_mark_and_predeath_snapshot():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    death = _function_body(source, "world.afterEvents.entityDie.subscribe(event=>{", "function focusUntilProperty(")
    assert "huntUntil>world.getAbsoluteTime()" in death
    assert 'dead.hasTag("gb_hunt_prey")' in death
    assert "&&huntSnapshot" in death


def test_hunting_drops_are_removed_before_the_chest_is_credited():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _function_body(source, "function depositHuntDrops(", "function openCommands(")
    assert "const restorePhysical=entry=>" in body
    assert body.index("entry.item.remove()") < body.index("stored.count=Math.min(9999")
    assert body.index("entry.stack.amount=remaining") < body.index("stored.count=Math.min(9999")
    assert body.index("if(!saveProfile(player,p)){") > body.index("stored.count=Math.min(9999")
    failed = body.index("if(!saveProfile(player,p)){")
    assert "restoreProfileState(p,profileBefore)" in body[failed:]
    assert "for(const entry of consumed)if(!restorePhysical(entry))restored=false;" in body[failed:]
    assert "No Army Loot Chest credit was created." in body
    assert "cleanupFailed" not in body


def test_hunting_kill_credit_must_match_the_attacking_legions_owner():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    death = _function_body(source, "world.afterEvents.entityDie.subscribe(event=>{", "function focusUntilProperty(")
    assert 'const killerOwner=String(killer?.getDynamicProperty?.("gravebound:owner")||"");' in death
    assert "killerOwner===huntOwner" in death
def test_partial_item_delivery_never_reports_failure_after_inventory_mutation():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _function_body(source, "function give(", "function countItem(")
    assert "const requested=Math.max(1,Math.floor(Number(count)||1))" in body
    assert "before=countItem(player,id)" in body
    assert "delivered=Math.max(0,countItem(player,id)-before)" in body
    assert "if(delivered>0)" in body
    assert "return true;" in body[body.index("if(delivered>0)"): ]
    assert "return false;" in body
    assert "no resource refund was issued for an item already placed in your inventory." in body


def test_army_loot_recredits_only_verified_undelivered_inventory_remainder():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _function_body(source, "function collectArmyLoot(", "function updateHuntingSquads(")
    assert "const undeliveredByType=new Map();" in body
    assert "beforeCount=countItem(player,item.typeId)" in body
    assert "afterCount=countItem(player,item.typeId)" in body
    assert "if(!dropped)throw new Error(\"overflow drop was not created\");" in body
    assert "if(remaining>0)undeliveredByType.set(item.typeId" in body
    assert "restoredToChest+=moved;" in body
    assert body.index("if(restoredToChest>0&&!saveProfile(player,p))") < body.index("say(player,\"Army loot withdrawn.")

def test_take_item_validates_positive_amount_and_rolls_back_partial_inventory_mutation():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    body = _function_body(source, "function takeItem(", "function give(")
    assert "if(!Number.isFinite(requested)||requested<=0" in body
    assert "const before=[];let available=0;" in body
    assert "container.setItem(slot,take<stack.amount?new ItemStack(id,stack.amount-take):undefined);" in body
    assert "for(let slot=0;slot<before.length;slot++)try{container.setItem(slot,before[slot]);}" in body
    assert "inventory removal read-back mismatch" in body
    assert "rollback "+(restored?\"verified\":\"could not be verified\")" in body

def test_spell_timer_entries_must_be_finite_nonnegative_numbers():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    cooldown = _function_body(source, "function spellCooldownReady(", "function castSpell(")
    assert "for(const [key,value] of Object.entries(timers))" in cooldown
    assert 'typeof value!=="number"' in cooldown
    assert "!Number.isFinite(value)" in cooldown
    assert "value<0" in cooldown
    assert "spell timer entry is invalid" in cooldown
