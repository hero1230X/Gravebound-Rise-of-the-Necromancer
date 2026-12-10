# Abyssal Colossus — Ritual Boss Completion

## Summoning contract

The Abyssal Colossus is a Grimoire-native ritual boss, not an exotic discovery and not a normal permanent legion summon. Binding requires **Rank 5 (Lich Sovereign)**, **Ritual Tier 4**, a Soul Altar within six blocks, and:

- 620 mana
- 3 physical Soul Cores
- 2 Eclipse Hearts
- 30 Void Souls
- 24 Ancient Souls
- 18 Sovereign Souls
- 6 Refined Souls

Only one ritual boss may be bound at a time. It occupies the dedicated boss slot, separate from the 20-unit permanent legion capacity. The costs are transactional: failed spawning or owner binding refunds soul costs and returns catalysts. The Colossus is individually owner-bound, command-integrated and uses the shared necromancer progression system, including offline reward queuing.

## Combat identity and rank progression

- Innate role: **Hexer**.
- Champion and Legendary doctrines: **Soul Harbinger** and **Plague Oracle**.
- Base: 2,200 health, 52 attack, 0.21 movement.
- Elite: 3,036 health, 63 attack, 0.218 movement.
- Champion: 4,004 health, 77 attack, 0.227 movement.
- Legendary: 5,390 health, 95 attack, 0.239 movement.
- Harbinger variants 20/40 and Plague Oracle variants 21/41 retain Champion/Legendary combat values.

Its soul classification is Sovereign. It remains a grounded, heavy leviathan with its large collision profile, water-capable navigation, owner follow/guard/assault commands and hostile hunting behavior.

## Three-stage abyssal encounter

The phase controller advances at 66% and 30% health. Phase II and III call two and three temporary Soul Devourer reinforcements, respectively. Reinforcements are converted to owned boss allies and receive a timed encounter lifetime. Their owner ID and `gb_owned` identity are assigned directly from the boss record, even if the summoner is offline; their kills therefore enter that owner's offline progression queue and they are excluded from hostile targeting. Each ascension strengthens the Colossus, grants resistance and applies phase-scaled slow/weakness to nearby hostile quarry.

The signature loop runs every 220 ticks. It first telegraphs a wide pressure ring. Phase I detonates one pressure wave; Phase II adds inward undertow impulses before the strike; Phase III performs two successive pressure collapses—an inner crushing wave followed by the wider outer surge. The later phase increases the telegraph radius, target cap and control effects. Target selection explicitly excludes players and all gb_owned allies.

## Rank effects and model anchors

Champion effects cover variants 2, 20 (Soul Harbinger) and 21 (Plague Oracle). Legendary effects cover variants 3, 40 and 41. The Champion emits blue-teal soul motes from the core and maw; Legendary adds abyss sigil pulses at crown, spines, maw and core. Four named anchors are present across all 15 base, rank, doctrine and evolution geometry definitions (60 placements). The six personal-evolution marks remain independent of rank variants.

## Verification boundary

- test_abyssal_colossus_rank_effects.py: rank selectors, animation bindings, particle assets, all geometry anchors and combat variants.
- test_abyssal_colossus_rank_completion.py: ritual requirements, boss slot, owner binding, Sovereign classification, Hexer role/doctrines, rank stats, phase thresholds, Soul Devourer reinforcements, pressure signatures, target safety and shared owner progression, including offline reinforcement ownership and kill-credit queuing.
- Source Validation and Android package CI cover static validation, Mojang Creator Tools and installable package checks. They do not replace live Minecraft Bedrock gameplay verification on Android.
