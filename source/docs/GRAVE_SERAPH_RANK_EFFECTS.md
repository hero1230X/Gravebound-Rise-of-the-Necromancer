# Grave Seraph — Rank Completion

## Summon contract

Grave Seraph is a Grimoire-native Unique undead, not an exotic discovery. Its binding requires **Rank 4 (Archon)**, **Ritual Tier 4**, a Soul Altar within six blocks, and:

- 330 mana
- 2 physical Soul Cores
- 12 Ancient Souls
- 14 Arcane Souls
- 8 Sovereign Souls
- No Eclipse Heart

The Soul Core and soul costs are charged transactionally and refunded if the spawn or ownership binding fails. It is a permanent, individually owned legion unit and counts against the normal 20-unit permanent roster capacity.

## Combat identity

- Innate role: **Support**.
- Champion and Legendary doctrine choices: **Grave Cantor** (focused field medic) and **Soul Shepherd** (cohort-wide ward keeper).
- Base combat values: 310 health, 25 attack, 0.32 movement.
- Elite: 428 health, 30 attack, 0.333 movement.
- Champion: 564 health, 37 attack, 0.346 movement.
- Legendary: 760 health, 46 attack, 0.365 movement.

The species pulse restores nearby allied undead and grants resistance. Champion/Legendary pulses expand the support radius and strength; Legendary adds absorption. The ascended pulse also applies a modest weakening strike to nearby hostiles. The unit retains flight, owner binding, follow/guard/assault command integration and normal permanent-unit identity/evolution systems.

## Shared necromancer progression

Kills credited to the Grave Seraph are handled by the shared owned-undead kill-credit path. The necromancer receives the classified soul and progression reward, including offline reward queuing when the owner is not present. This is the same owner progression path used by the rest of the permanent legion.

## Visual rank/evolution coverage

Champion effects cover variants 2, 18 (Grave Cantor) and 19 (Soul Shepherd). Legendary effects cover variants 3, 38 and 39. The four anatomy locators—reliquary core, halo, left upper wing and right upper wing—are verified across all 15 rank, specialist and evolution geometry definitions (60 locator placements). The six personal-evolution marks remain separate from rank variants.

## Verification boundary

- `test_grave_seraph_rank_effects.py`: particle selectors, animation bindings, model locator coverage, particle definitions/textures and baseline combat contract.
- `test_grave_seraph_rank_completion.py`: Unique summon costs/gates, ownership, Sovereign classification, Support role/doctrines, rank stats, pulse scaling and shared online/offline owner kill progression.
- Source Validation and package CI provide static, Creator Tools and installable add-on checks. They do **not** replace live Minecraft Bedrock gameplay verification on Android.
