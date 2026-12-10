# Pre-release security and runtime audit — v2.42.31

## Persistence and reward integrity

- Soul rewards snapshot the complete player profile before mutation. A failed profile write restores the in-memory profile before a retry can be queued.
- Rank advancement messages are emitted only after the profile write succeeds.
- Offline owned-undead kill credits use per-soul monotonic acknowledgement counters committed in the same profile write as the reward. A failed world-queue cleanup cannot pay an already-committed credit twice.
- Exotic encounter discoveries roll back failed profile writes before adding the discovery to the offline retry queue. Offline restoration retains its queue until the profile write succeeds.
- Crypt completion persists its one-way completion flag and recipient list before distributing rewards. Each player reward is committed with a site receipt, then acknowledged in the world ledger. Unclaimed rewards are retried on player spawn; receipts prevent duplicate payment if ledger acknowledgement fails.
- Crypt ledger pruning preserves sites with outstanding reward recipients.

## Bedrock runtime and package integrity

- Geometry locator rotations, animation bone maps, client animation rig references, and supported Molang variant queries are checked by the final preparation and release gates.
- The Skeletal Thrall and Bone Archer active rigs are validated against every geometry selected by their client entities.
- Texture optimization and the hard texture-memory budget remain part of the package pipeline.
- Behavior Pack and Resource Pack versions and their dependency are aligned to 2.42.31.
- GitHub Actions dependencies are pinned to Node 24-compatible releases.

## Verification boundary

Automated validation covers source tests, JavaScript syntax, resource-pack invariants, package/archive integrity, and Mojang Creator Tools validation. It does not prove live Bedrock behavior, Android rendering, touch UI behavior, multiplayer synchronization, or gameplay balance. Those remain the final acceptance tests after the repository and package gates pass.

## Follow-up hardening from the final static audit

- Offline kill-credit batches validate the soul kind and amount against the queue contract (maximum 100,000 per kind). Soul and XP totals are applied as a batch, while only the newest 120 journal records are generated, matching the persisted journal cap without discarding reward totals.
- Loaded soul balances, school levels, and XP are normalized to finite, non-negative numeric values before profile use.
- School mastery decrements its School Point only as part of a profile snapshot/commit/rollback flow; it reports success only after the save succeeds.
- Hunting loot capture takes a pre-kill item snapshot before marking prey. The snapshot cache is bounded to 256 entities, hunt claims expire, and a claim is accepted only when the attacking owned hunting unit belongs to the recorded owner.
- Hunting-drop transfer is fail-closed: physical item removal/reduction is verified before the chest balance is committed. Cleanup failures create no chest credit and attempt to restore every affected world item. If the profile commit fails, the previous profile is restored and physical drops are recreated or reset; failed restoration is logged rather than risking a duplicate chest credit.
- Regression tests cover bounded batches, numeric normalization, School Point rollback, pre-kill snapshots, cache limits, owner matching, stale claims, and item-cleanup rollback.


## Additional profile integrity control

- A malformed, non-object, or unreadable player profile is quarantined instead of silently replaced with a fresh profile. Profile writes are blocked while quarantined, preserving the original dynamic-property value. An explicit operator reset is the only path that clears quarantine, and the reset is reported as successful only after the new profile is saved.

## Spell transaction boundary

- Spell mana is durably debited before effects, and cooldown persistence is verified before the first effect. If cooldown commit fails, the cast is cancelled and the mana refund is saved before returning. Once world effects begin, later failures do not refund mana or clear the cooldown, because Bedrock damage/effects/teleports cannot be rolled back atomically; this prevents partial-effect free casts.

- Spell cooldown reads are also fail-closed: unreadable, malformed, non-string, or non-object timer data cancels the cast without overwriting the saved timer value.

## Physical item delivery boundary

- Item delivery compares the inventory count before and after insertion. If inventory mutation partially succeeds but overflow spawning fails, delivery is treated as partially committed rather than returning failure and triggering a full resource refund. The remaining quantity is reported as undelivered; this prefers a shortfall over a free partial item.

- Raise Fallen now passes its cooldown into the summon transaction. The cooldown is committed after mana/capacity/spawn-position preflight but before entity creation, so a cooldown-storage failure cannot create a temporary undead without a cooldown.

## World crypt-ledger quarantine

- A missing crypt registry still initializes a new world normally. A present but unreadable, malformed, oversized, wrong-version, or duplicate-site registry is quarantined instead of being silently replaced with an empty registry. Crypt generation, key drops, gate unlocks, exotic discoveries, completion rewards, and encounter updates stop while quarantined. Writes are read back and verified; ambiguous persistence failures quarantine further writes to prevent duplicate rewards or lost completion state.

- Crypt gate unlocking now restores the physical gate if the world-ledger commit fails. The key is not refunded after an ambiguous save result, avoiding a possible free key. Crypt keybearer claims are committed before physical key delivery, so a failed registry write cannot create a repeatable key drop.

- Army Loot Chest withdrawal now verifies each inventory mutation, counts successfully delivered overflow drops only when `spawnItem` returns an entity, and re-credits any verified undelivered remainder to the chest. If the delivery result cannot be measured, it fails closed rather than restoring a possibly duplicated balance.

## Physical catalyst removal

- Physical item removal now rejects zero/negative/non-finite quantities, snapshots every inventory slot before mutation, verifies the resulting count, and restores the original stacks if any slot operation fails or the read-back differs. This prevents a partial catalyst removal from being reported as a successful full transaction.

- Spell cooldown validation now checks every stored entry, not only the root JSON shape. Non-numeric, non-finite, negative, or empty-key timer records cancel casting without overwriting the saved timer map.

## v2.42.31 package release

- This release is version-only relative to the statically validated v2.42.30 source state. The package workflow applies the v2.42.31 version mutator after all v2.42.30 runtime/security preparations, then reruns the complete release gate, source test suite, package archive audit, and Mojang Creator Tools validation against the exact v2.42.31 artifact.
