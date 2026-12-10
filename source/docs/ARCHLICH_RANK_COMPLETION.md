# Archlich completion

## Grimoire contract
Archlich is a Grimoire-native Rank 5 / Ritual Tier 4 summon. It costs 290 mana, 15 Arcane Souls, 5 Sovereign Souls, 8 Void Souls and 7 Ancient Souls. It is classified as Arcane, has the Hexer combat role, and is an ownable permanent undead. It retains native flight, owner-follow support, a 30-block ranged attack radius and shulker-bullet staff/orb casting.

## Native rank stats
- Standard: 238 health, 11 attack, 0.265 movement, variant 0.
- Elite: 309 health, 13 attack, 0.2756 movement, variant 1.
- Champion: 405 health, 15 attack, 0.2862 movement, variant 2.
- Legendary: 524 health, 18 attack, 0.2968 movement, variant 3.

## Hexer doctrines
The previous specialist component groups were Soul Sniper and Bone Ballista, both Artillery doctrines. Archlich is a Hexer, so those forms could not pass the role guard. Replaced with:
- Champion Soul Harbinger, variant 20.
- Champion Plague Oracle, variant 21.
- Legendary Soul Harbinger, variant 40.
- Legendary Plague Oracle, variant 41.

All four forms now preserve the correct rank stats. Rank and appearance events clear obsolete and competing doctrine groups. Client selectors now include the matching native and Hexer doctrine variants.

## Rank effects and evolution visuals
Champion Mote and Legendary Crown/Sigil effects remain attached to the orb, staff and halo locators across four rank meshes and seven evolution meshes. Both normal ascended and Champion/Legendary missing-species pulse branches remain active. The latter expands the target radius and count, increases damage and debuffs, and grants nearby allies resistance.

## Necromancer progression
Archlich is included in the shared owned-undead kill-credit system. Its kills and those of other permanent undead owned by the same necromancer advance the owner's classified soul/knowledge progression. Projectile owner resolution, offline reward queuing, exotic encounter discovery and individual undead combat XP remain in the inherited system.

## Verification boundary
Regression coverage checks the summon contract, ownership, Arcane classification, Hexer role, flight, ranged attack, rank stats, doctrine group/event cleanup, selectors, visual locators, particles, both ascended pulse paths and shared owner progression. CI package validation does not replace in-game acceptance. Bedrock Android gameplay must still verify flight/targeting, projectile cadence, doctrine visuals, particle anchors and mobile performance.
