# The Hollow King — Ritual Boss Completion

## Summoning contract

The Hollow King is a Grimoire-native ritual boss, not an exotic discovery and not a normal permanent legion summon. Binding requires **Rank 5 (Lich Sovereign)**, **Ritual Tier 4**, a Soul Altar within six blocks, and:

- 480 mana
- 2 physical Soul Cores
- 1 Eclipse Heart
- 24 Ancient Souls
- 24 Void Souls
- 14 Sovereign Souls
- 4 Refined Souls

Only one ritual boss may be bound at a time. It uses the dedicated boss slot rather than the 20-unit permanent legion capacity. The ritual costs are transactional and refunded if the spawn or owner binding fails. The King is individually owner-bound and command-integrated; its kills use the shared necromancer progression path, including offline reward queuing.

## Combat identity and rank progression

- Innate role: **Hexer**.
- Champion and Legendary doctrines: **Soul Harbinger** (focused suppression) and **Plague Oracle** (area attrition).
- Base: 1,500 health, 44 attack, 0.28 movement.
- Elite: 2,070 health, 54 attack, 0.291 movement.
- Champion: 2,730 health, 65 attack, 0.302 movement.
- Legendary: 3,675 health, 80 attack, 0.319 movement.
- Harbinger variants 20/40 and Plague Oracle variants 21/41 retain the corresponding Champion/Legendary combat values.

The King remains a flying spectral monarch with persistent identity, owner follow/guard/assault commands and a delayed rift strike against hostile targets.

## Three-stage rift encounter

The phase controller advances at 66% and 30% health. Phase II calls two temporary Void Revenant reinforcements; Phase III calls three. The King gains phase-scaled strength and speed, with slow falling refreshed during ascension.

Its signature loop runs on a 220-tick cadence. Phase I marks one rift, Phase II marks two staggered rifts and Phase III marks three. Each rift has a visible telegraph, then collapses after a staggered delay; later phases increase radius, damage and control effects. Boss target helpers explicitly exclude players and all gb_owned allies.

## Rank effects and model anchors

Champion effects cover variants 2, 20 (Soul Harbinger) and 21 (Plague Oracle). Legendary effects cover variants 3, 40 and 41. The previous Hollow King models had no geometry locators; this completion adds four named anchors—core, crown and paired rift anchors—to all 15 rank, doctrine and evolution geometry definitions (60 placements). Champion and Legendary particle animations use those anchors and existing Void Rift / Abyssal Eye texture assets.

The six personal-evolution marks (spectral, royal and corrupted ascendant/exalted) remain distinct from rank variants and are preserved by the entity event contract.

## Verification boundary

- test_hollow_king_rank_effects.py: all rank/doctrine/evolution geometry anchors, particle selectors, animation bindings and texture references.
- test_hollow_king_rank_completion.py: ritual costs/gates, dedicated boss slot, owner binding, Void classification, Hexer doctrines, rank stats, phase escalation, Void Revenant reinforcements, safe target filtering and shared owner progression.
- Source Validation and Android package CI provide static, Creator Tools and installable add-on checks. They do not replace live Minecraft Bedrock gameplay verification on Android.
