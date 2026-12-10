# Plague Hierophant completion

## Grimoire contract
Plague Hierophant is a Grimoire-native Rank 3 / Ritual Tier 3 summon. It costs 175 mana, 10 Arcane Souls, 4 Void Souls and 3 Ancient Souls. It is classified as Arcane, has the Hexer combat role, and is an ownable permanent undead. The ranged shulker-bullet censer/staff attack and owner-follow behavior remain intact.

## Rank progression
- Standard: 112 health, 5 attack, 0.23 movement, variant 0.
- Elite: 146 health, 6 attack, 0.2392 movement, variant 1.
- Champion: 190 health, 7 attack, 0.2484 movement, variant 2.
- Legendary: 246 health, 8 attack, 0.2576 movement, variant 3.

## Hexer doctrines
The prior component groups were Soul Sniper and Bone Ballista, which belong to the Artillery role and therefore failed the doctrine role guard. They are replaced by the valid Hexer doctrines:
- Champion Soul Harbinger, variant 20.
- Champion Plague Oracle, variant 21.
- Legendary Soul Harbinger, variant 40.
- Legendary Plague Oracle, variant 41.

Doctrine forms now preserve the matching Champion/Legendary stats and rank-cleanup events remove every incompatible doctrine group. RP effect selectors now include native and correct Hexer doctrine variants.

## Species pulses
The existing Champion Miasma and Legendary Pestilence particle effects remain attached to the censer, staff and halo locators across all four rank meshes and seven evolution meshes. The species pulse applies poison, weakness and slowness to enemy groups; the ascended branch expands the affected radius, targets and effect duration/strength by rank.

## Necromancer progression
Plague Hierophant remains in the shared owner kill-credit path. Its kills and kills by other permanent undead owned by the same necromancer progress that owner's classified soul/knowledge track; projectile ownership resolves to the necromancer, offline rewards queue, and individual permanent-undead combat XP remains distinct.

## Verification boundary
Regression tests cover summon costs, ownership, classification, Hexer role, rank stats, doctrine group/event cleanup, rank selectors, particle locators, both species-pulse branches and shared owner kill progression. CI package validation is separate from in-game acceptance. Bedrock Android gameplay still needs to verify ranged targeting, projectile cadence, doctrine appearance, particle anchors and mobile performance.
