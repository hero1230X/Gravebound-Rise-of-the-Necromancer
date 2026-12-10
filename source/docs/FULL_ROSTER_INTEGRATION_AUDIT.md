# Full Roster Integration Audit

Audit branch: `feature/full-roster-integration-audit`
Audit base: `feature/soul-devourer-rank-completion` (Soul Devourer PR #49)
Audit scope: complete 24-undead roster, stacked implementation PRs #31–#49, shared progression, ownership, summon economy/capacity, discovery rules, assets, and CI.

## Roster and ownership registry

The Grimoire registry contains 24 unique identifiers: 19 standard permanent recruits, two ritual-bound unique undead, and three ritual bosses. The Behavior Pack entity set and Resource Pack client-entity set are each expected to match the same 24 identifiers exactly. The shared owned-entity registry must also contain every one of those 24 identifiers so commands, identity, ownership and follow behavior do not silently omit a newly added unit.

Crypt Stalker is deliberately a normal Grimoire recruit (Rank 2 / Ritual Tier 2), not an exotic discovery. The three discovery-gated exotic bindings are Ashen Revenant, Void Revenant and Soul Devourer. Their site-style and keybearer/warden predicates are separate from the standard Crypt Stalker contract. Exotic discovery unlocks Grimoire knowledge; it does not spawn a free unit.

## Shared kill progression and persistence

Player kills and kills made by owned undead use the same soul classification and necromancer XP progression. Projectile damage is resolved to its projectile owner before player or owned-undead attribution. Owned-undead kills grant individual combat XP only to permanent legion units; temporary boss reinforcements still credit the owning necromancer.

The audit identified a save-result propagation defect: the kill-credit helper previously treated a reward as successful even if the player's dynamic-property profile failed to save. It now propagates `saveProfile` success from `updateRank` through `addSoul` and `grantNecromancerKillProgress`. A failed owned-undead reward save is therefore retained in the offline reward queue; a failed direct-player reward save is queued as well.

Offline kill rewards contain multiple soul types. Queue processing now removes each soul-type entry only after that type's profile update has saved successfully. If a later type fails, already-acknowledged types are not paid again on the next spawn. Exotic discovery remains a separate offline queue and is still applied as a knowledge unlock only.

## Summon economy and limits

The summon path is expected to enforce rank and ritual tier, ritual-only UNIQUE and boss entry points, a Soul Altar within six blocks for UNIQUE/boss binding, physical Soul Core/Eclipse Heart catalysts, and transactional refunds if binding fails. Capacity is intentionally divided into 20 permanent regular legion slots, one ritual-boss slot, and four temporary reinforcement slots. Temporary reinforcements cannot bypass permanent exotic discovery.

## Roles, rank forms and assets

The roster's role mapping feeds doctrine eligibility and tactical behavior. Champion and Legendary appearance events must only select doctrines compatible with the entity's combat role. The v2.42.29 Wraith Soul Executioner redesign makes Wraith a ranged Artillery unit, so its prepared forms now use Soul Sniper and Bone Ballista doctrines (variants 16/17 and 36/37), with dedicated generated meshes and preserved aliases for older saved variants. Rank stats, component groups, behavior variants, Resource Pack geometry selectors, evolution forms, locators and particle references must remain consistent across all 24 entities.

The CI release gate independently inspects source packs and the final archive for pack manifests, identifiers, JSON validity, path collisions, geometry/animation/render-controller references, texture/audio references, locator and animation-rig integrity, and archive safety. Mojang Minecraft Creator Tools validation is run separately from the project regression suite.

## PR lineage reconciliation

All implementation PRs #31–#49 were inspected as open draft, unmerged branches. Two compare operations reported divergence:

- PR #39 (Crypt Chariot) had three commits behind its Soul Reaver base. Direct comparison of the Soul Reaver Behavior Pack entity and both Soul Reaver rank test files showed that the parent fixes are already present byte-for-byte in the #49 integration tree. No additional backport is needed.
- PR #42 (Eclipse Abomination) had one commit behind its Archlich base. The missed Plague Hierophant regression-test correction is present in the downstream tree: the base rank uses `minecraft:mark_variant`, and the function-boundary test searches for an actual newline. Downstream PRs and the final integration tree inherit that correction.

The source-validation and package workflow branch filters now include the Wraith, Crypt Stalker, Hollow King and full-roster audit branches for push events, matching the pull-request coverage. The sequential release preparation pipeline remains authoritative for the runtime banner and manifest version; the source banner is intentionally left at its expected pre-preparation stage so the version scripts remain idempotent.

## Verification boundary

Static tests and CI can verify JSON, references, schema, script syntax, package integrity and simulated behavior. They cannot establish actual Bedrock runtime behavior or Android rendering/performance. Installation and in-game verification on the target Minecraft Bedrock Android version remain a separate acceptance step. No implementation PR is merged by this audit.
