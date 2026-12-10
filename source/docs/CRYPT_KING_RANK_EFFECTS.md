# Crypt King — Ritual Boss Completion

## Summoning contract

Crypt King is a Grimoire-native ritual boss, not a regular permanent roster summon or an exotic discovery. Binding requires **Rank 3**, **Ritual Tier 3**, a Soul Altar within six blocks, and:

- 300 mana
- 1 physical Soul Core
- 18 Ancient Souls
- 20 Warrior Souls
- 6 Sovereign Souls
- No Eclipse Heart

The boss ritual flag is mandatory. Only one ritual boss may be bound at a time; it uses the dedicated boss slot rather than the 20-unit permanent legion capacity. Catalyst and soul costs are refunded if the spawn or owner binding fails. The boss is still individually owned, tamed to its necromancer, commandable and tracked in the profile. Its kills feed the shared necromancer soul/progression path, including the offline owner reward queue.

## Combat identity and ascension

- Innate combat role: **Bulwark**.
- Champion and Legendary doctrine choices: **Bastion Warden** (self/cohort defence) and **Grave Sentinel** (protective intercession).
- Base: 1,150 health, 36 attack, 0.24 movement.
- Elite: 1,587 health, 44 attack, 0.25 movement.
- Champion: 2,093 health, 53 attack, 0.259 movement.
- Legendary: 2,818 health, 66 attack, 0.274 movement.
- Doctrine variants preserve those rank stats: Champion variants 12/13; Legendary variants 32/33.

The King remains a heavy melee royal bulwark with 0.95 knockback resistance, a 2.55 × 3.2 collision profile, persistent entity identity and owner follow/guard/assault integration.

## Three-stage boss encounter

The boss phase controller advances at health ratios 66% and 30%. Phase II calls two Crypt Stalker honor guards; Phase III calls three. Adds are temporarily bound to the same owner and marked as boss reinforcements.

The signature loop runs on a 220-tick cadence. The King marks a visible cleave ring before impact; the warning radius expands by phase (4.6, 5.2, 6.1 blocks). Phase III alternates the cleave with an Execution Decree: a focused 3.8-block mark followed by a delayed strike. Boss attacks target hostile entities only and explicitly exclude players and owned allies. Later phases empower nearby honor guards and grant the King defensive resistance.

## Visual rank and evolution coverage

Champion aura selectors cover variants 2, 12 (Bastion), and 13 (Grave Sentinel). Legendary crown selectors cover variants 3, 32, and 33. Four dedicated locators—throne-ribcage core, crown arch, and paired royal pillars—are present on all 15 rank, specialist and evolution geometry definitions (60 locator placements). The six personal-evolution marks (spectral, royal and corrupted ascendant/exalted) remain distinct from rank variants. Champion/Legendary particles reuse the existing soul-mote and grave-sigil textures.

## Verification

- `test_crypt_king_rank_effects.py`: existing selector, animation, particle, geometry-locator and rank-value coverage.
- `test_crypt_king_rank_completion.py`: ritual gates/costs, dedicated boss slot, owner binding, Warrior soul classification, shared online/offline owner progression, Bulwark doctrines, all rank stats, phase escalation, reinforcements, safe boss target filtering and six evolution marks.
- Source Validation and Android package CI provide static, Creator Tools and installable add-on checks. They do **not** replace live Minecraft Bedrock gameplay verification on Android.
