# Grave Arcanist — rank and progression completion

## Grimoire summon

The Grave Arcanist is a native Grimemore summon, not an exotic encounter unlock. It requires Necromancer Rank 2 / Ritual Tier 2 and costs 105 mana, 6 Arcane Souls, 2 Raw Souls and 1 Void Soul. The unit is an owned allied undead and is classified as Arcane for soul accounting.

It occupies the **Hexer** combat role. Its ranged attack uses a shulker-bullet projectile with a 22-block attack radius, while its owner-follow component group remains available to the legion command system.

## Rank progression

| Rank | Health | Attack | Movement | Variant |
|---|---:|---:|---:|---:|
| Standard | 84 | 8 | 0.2400 | 0 |
| Elite | 108 | 10 | 0.2496 | 1 |
| Champion | 139 | 12 | 0.2592 | 2 |
| Legendary | 176 | 14 | 0.2688 | 3 |

## Hexer doctrine appearance correction

The previous appearance groups were keyed to Soul Sniper and Bone Ballista, which are **Artillery** doctrines. The Grave Arcanist is a Hexer, so those forms could not be selected by the role-guarded doctrine appearance synchronizer. Their old variant mapping also reduced the unit from its Champion/Legendary rank stats to 51/69 health and 7/9 attack.

The groups and events are now keyed to the Arcanist's actual Hexer doctrines:

| Doctrine | Champion variant | Legendary variant |
|---|---:|---:|
| Soul Harbinger | 20 | 40 |
| Plague Oracle | 21 | 41 |

These doctrine appearances preserve the unit's corresponding rank stats: 139 health / 12 attack at Champion and 176 health / 14 attack at Legendary. The shared render-controller geometry array already reserves the matching Harbinger and Plague Oracle slots.

The six personal evolution marks — Spectral, Royal and Corrupted at Ascendant and Exalted stages — remain separate from the doctrine and rank channels.

## Signature spell pulse

At Standard and Elite rank, the pulse damages up to two hostiles within 22 blocks for 6 rank-scaled magic damage, applies Weakness and creates a soul-line effect.

Champion expands to three targets and 11 rank-scaled damage. Legendary reaches up to five targets and 15 rank-scaled damage, with a stronger and longer Weakness effect. The pulse damage source remains the Grave Arcanist, preserving its owned-undead combat attribution.

## Rank visuals

- **Standard and Elite:** no persistent rank aura.
- **Champion:** soul motes emitted from the core locator.
- **Legendary:** a sigil effect emitted from the sigil locator.

The effect selectors cover Standard Champion/Legendary variants and the appropriate Hexer doctrine variants. Existing rank and evolution meshes retain the core and sigil locators across all four rank meshes and seven personal evolution meshes. Particle animation events and texture references are verified by the companion rank-effects tests.

## Shared necromancer progression

The Grave Arcanist is in the owned-entity registry and uses Arcane soul classification. Kills by an owned Arcanist flow through the same necromancer soul/XP grant helper as player kills. Projectile kills are attributed to the projectile owner; rewards for offline owners are queued and restored when they return. Permanent Arcanists also retain their separate personal kill and combat-XP service record.

## Verification boundary

Completion tests cover summon registration/cost, Arcane classification, Hexer role, projectile/ranged setup, owner follow, rank growth, correct doctrine form events and variant values, rank-stat preservation, six personal evolution marks, normal and ascended spell pulses, shared owned-kill progression, visual selectors, render-controller geometry indices and locators across all 11 meshes.

CI and Android add-on validation are static checks. They do not replace live Bedrock Android testing for projectile tracking, spell timing, target selection, particle alignment or mobile performance.
