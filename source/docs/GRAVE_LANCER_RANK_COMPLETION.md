# Grave Lancer — rank and progression completion

## Grimoire summon contract

The Grave Lancer is a Grimoire-native mounted pursuit unit, not an exotic encounter unlock. It requires Necromancer Rank 3 / Ritual Tier 3 and costs 138 mana, 6 Warrior Souls, 5 Beast Souls and 3 Arcane Souls. Its creature category is Beast for soul accounting. The entity remains a player-owned allied undead with follow/guard command support and the skirmisher combat role.

## Rank progression

| Rank / form | Health | Attack | Movement | Variant |
|---|---:|---:|---:|---:|
| Standard | 132 | 18 | 0.3700 | 0 |
| Elite | 169 | 21 | 0.3848 | 1 |
| Champion | 218 | 24 | 0.3996 | 2 |
| Legendary | 277 | 28 | 0.4144 | 3 |
| Champion Ravager | 324 | 31 | 0.2590 | 10 |
| Champion Oathbreaker | 324 | 31 | 0.2590 | 11 |
| Legendary Ravager | 436 | 38 | 0.2740 | 30 |
| Legendary Oathbreaker | 436 | 38 | 0.2740 | 31 |

Ravager and Oathbreaker doctrine variants remain distinct from the unit's six personal evolution marks: Spectral, Royal and Corrupted at Ascendant and Exalted stages. Doctrine and personal evolution appearance channels remain independent.

## Signature pursuit pulse

At Standard and Elite rank, the signature pulse selects one hostile within 15 blocks, grants the Lancer a brief Speed II surge, deals 9 rank-scaled damage and applies Slowness.

Champion expands the pulse into a 20-block pursuit strike against up to two targets, dealing 16 rank-scaled damage per target with stronger Slowness and a longer Speed surge. Legendary expands the reach to 24 blocks and the target cap to four, deals 20 rank-scaled damage and strengthens the Speed surge. Damage is attributed to the Grave Lancer entity.

## Rank visuals

- **Standard and Elite:** no persistent rank aura.
- **Champion:** repeated, restrained soul-lance sparks at the lance-tip locator.
- **Legendary:** a low-count spectral afterimage from the mount's rear locator, emitted only while moving.

The two locators exist on all four rank meshes and all seven personal evolution meshes. The render selectors cover the standard Champion/Legendary variants and their Ravager/Oathbreaker counterparts. Particle assets reuse existing Soul Lance and Wraith Afterimage textures.

## Shared necromancer progression

The Grave Lancer is included in the owned-undead registry. Its kills therefore use the same necromancer kill-credit path as player kills: hostile target soul classification and quantity are shared, necromancer rank XP is awarded through the same soul grant, and projectile damage is resolved to its owner first. If the owner is offline, credit is queued for their next spawn. Permanent Lancers also retain their separate individual kill and combat-XP service record.

## Validation boundary

Completion tests cover the summon definition and cost, Beast classification, skirmisher role, ownership/follow integration, all base/rank/doctrine stats, the standard and ascended pursuit pulses, shared owned-kill credit, offline credit restoration, particle selectors and assets, and locator coverage across all 11 meshes. Existing rank-effects regression tests cover the animation event counts and particle aliases.

CI and Android add-on packaging are static validation. They cannot prove mounted pathfinding, live target selection, pulse cadence, exact particle alignment or Android performance. Those still require in-game Minecraft Bedrock Android testing.
