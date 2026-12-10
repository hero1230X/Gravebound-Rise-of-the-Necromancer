# Crypt Chariot completion

## Grimoire contract
Crypt Chariot is a Grimoire-native Rank 4 / Ritual Tier 4 summon. It costs 210 mana, 9 Warrior Souls, 8 Ancient Souls, 7 Beast Souls and 2 Refined Souls. It is classified as a Warrior soul and its permanent legion combat role is Artillery. It remains an owned, followable siege carriage with a ranged shulker-bullet launcher.

## Rank and artillery doctrines
- Standard: 285 health, 18 attack, 0.205 movement, variant 0.
- Elite: 370 health, 21 attack, 0.2132 movement, variant 1.
- Champion: 484 health, 24 attack, 0.2214 movement, variant 2.
- Legendary: 627 health, 30 attack, 0.2296 movement, variant 3.
- Champion Soul Sniper and Bone Ballista use variants 16 and 17; Legendary forms use variants 36 and 37. Doctrine forms retain their matching rank's health, attack and movement values.

The previous Ravager/Oathbreaker appearances were Vanguard doctrines and could not be applied to this Artillery unit. They are removed. The two compatible artillery doctrines now have explicit component groups, appearance events, and effect selectors.

## Rank effects and siege pulse
Champion Siege Charge emits restrained soul motes at the chassis sigil and launcher muzzle. Legendary Gravewake adds low-count spectral pulses at the sigil, muzzle and both wheel hubs. The locators cover all four rank meshes and all seven evolution meshes.

Champion and Legendary species pulses target clustered hostiles in the existing siege radius, apply rank-scaled magic damage, slowness and weakness, and preserve the ranged siege identity.

## Owner progression
Crypt Chariot is included in the shared owner attribution path. A kill by the necromancer or a permanent owned undead contributes to the same necromancer's classified soul progression; projectile ownership is resolved, offline rewards are queued, and individual permanent-undead combat XP remains separate.

## Verification boundary
Automated source tests cover summon costs, ownership/follow behavior, classification, artillery role, rank stats, doctrine groups/events, pulse behavior, kill attribution and rank-effect locators/selectors. CI package validation is required. Bedrock Android gameplay verification remains a separate manual acceptance step.
