# Death Knight — Rank Completion and Verification

## Role and unlock
Death Knight is a Grimemore legion executioner, not an exotic encounter unlock. Its summon entry requires Necromancer Rank 3 / Ritual Tier 3 and costs 145 mana, 10 Warrior Souls, 5 Ancient Souls and 2 Void Souls. It remains a player-owned, follow-capable frontline unit and is classified as a Warrior for soul accounting.

## Rank progression
- Base: 178 health, 21 attack damage, 0.24 movement.
- Elite: 246 health, 26 attack damage, 0.25 movement.
- Champion: 324 health, 31 attack damage, 0.259 movement.
- Legendary: 436 health, 38 attack damage, 0.274 movement.

Champion and Legendary also have Ravager and Oathbreaker doctrine models. Personal spectral, royal and corrupted ascendant/exalted evolution marks remain independent from physical rank and doctrine.

## Signature — Reaping Strike
The ordinary rank pulse strikes up to seven nearby hostiles in a 5.2-block radius, dealing rank-scaled damage, applying Weakness and restoring the Death Knight through Regeneration. The ascended pulse prioritizes marked/high-priority and wounded hostiles, reaching two targets at Champion and four at Legendary, with stronger damage and Weakness; Legendary also gains a stronger self-heal.

## Verification
A focused regression suite now covers the summon and ownership contract, soul classification, rank stats, doctrine variants, evolution channels, model/texture/animation references and both Reaping Strike tiers. Mojang Creator Tools and CI validate source/package compatibility. Android Bedrock gameplay testing is still needed to confirm combat cadence, targeting, animation and mobile rendering in a live world.
