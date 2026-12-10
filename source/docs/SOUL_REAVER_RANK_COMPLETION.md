# Soul Reaver — summon, skirmisher doctrine and rank completion

## Grimoire summon contract
Soul Reaver is a Grimoire-native Rank 3 / Ritual Tier 3 mounted executioner. It costs 165 mana, 8 Warrior Souls, 6 Beast Souls, 4 Ancient Souls and 2 Void Souls. Its kill-reward classification is Warrior. It is not an exotic discovery unlock.

## Combat identity
The Soul Reaver is a player-owned mounted melee undead with walk navigation, owner-follow support and the Skirmisher combat role. Its hunting behavior targets hostile monsters and player-marked prey. Its signature reaping pulse selects the hostile with the lowest health ratio, applies a damaging scythe strike and weakness, accelerates the Reaver and restores its vitality through Regeneration. Champion and Legendary pulse values scale in range, damage and self-restoration.

## Rank progression
| Rank / form | Health | Attack | Movement | Variant |
|---|---:|---:|---:|---:|
| Standard | 178 | 24 | 0.3350 | 0 |
| Elite | 231 | 28 | 0.3484 | 1 |
| Champion | 303 | 32 | 0.3618 | 2 |
| Legendary | 392 | 40 | 0.3752 | 3 |

## Skirmisher doctrines
The previous component groups incorrectly exposed Vanguard-only Ravager and Oathbreaker forms. The Soul Reaver's role is Skirmisher, so its Champion and Legendary doctrine forms are now Veil Stalker and Riftblade. Their appearance events preserve the corresponding rank's health, attack and movement values.

| Doctrine | Champion variant | Legendary variant |
|---|---:|---:|
| Veil Stalker | 14 | 34 |
| Riftblade | 15 | 35 |

The matching render-controller slots and client geometry aliases were already present. Rank particle selectors now cover the standard Champion/Legendary variants and the two valid Skirmisher doctrine variants. The six personal evolution marks (Spectral, Royal, Corrupted at Ascendant and Exalted stages) remain separate from doctrine appearance.

## Rank effects
- Standard and Elite: no persistent rank aura.
- Champion: restrained violet soul motes pulse between the chest reliquary and scythe.
- Legendary: low-count spectral flame alternates between the reliquary and scythe.
- Dedicated locators are present on all four rank meshes and all seven evolution meshes.

## Shared necromancer progression
Soul Reaver is registered as an ownable undead. Its kills use the same shared necromancer kill-credit path as player kills: projectile damage resolves to the projectile owner, hostile deaths are classified and awarded to the owning necromancer, offline owner rewards are queued, and permanent undead retain their own individual combat record. Soul Reaver's own kills classify as Warrior Souls; the victim's soul category determines the actual reward.

## Validation boundary
Regression tests cover the summon and costs, Warrior classification, Skirmisher role, ownership/follow behavior, base and rank statistics, corrected doctrine forms and events, all six personal evolution marks, signature rank pulses, shared kill attribution, render selectors, particle events and all 11 locator meshes.

CI and package checks provide static validation only. Android gameplay verification is still required for mounted pathfinding, target selection, pulse cadence, particle alignment and mobile performance.
