# Soulweaver — rank and progression completion

## Grimoire summon

The Soulweaver is a native Grimemore support summon, not an exotic encounter unlock. It requires Necromancer Rank 3 / Ritual Tier 3 and costs 136 mana, 7 Arcane Souls, 3 Ancient Souls and 1 Refined Soul. It is an owned allied undead, classified as Arcane for soul accounting and assigned to the Support combat role.

The unit is a floating support mystic with native flight movement/navigation and owner-follow support through the legion command system.

## Rank progression

| Rank | Health | Attack | Movement | Variant |
|---|---:|---:|---:|---:|
| Standard | 96 | 2 | 0.2500 | 0 |
| Elite | 123 | 3 | 0.2600 | 1 |
| Champion | 158 | 4 | 0.2700 | 2 |
| Legendary | 202 | 5 | 0.2800 | 3 |

## Support doctrine appearance correction

The prior form configuration used Ravager and Oathbreaker variants, which are Vanguard doctrines. The Soulweaver is a Support unit; its compatible doctrine identities are **Grave Cantor** and **Soul Shepherd**. The previous variants could not be applied by the role-guarded doctrine synchronizer.

The old Vanguard groups/events have been replaced with the correct Support forms:

| Doctrine | Champion variant | Legendary variant |
|---|---:|---:|
| Grave Cantor | 18 | 38 |
| Soul Shepherd | 19 | 39 |

Each doctrine appearance retains the matching physical rank stats: Champion forms use 158 health / 4 attack / 0.27 movement; Legendary forms use 202 health / 5 attack / 0.28 movement. The shared render-controller array already reserves the matching variant indices and Soulweaver geometry aliases.

The six personal evolution marks — Spectral, Royal and Corrupted at Ascendant and Exalted stages — remain separate from doctrine and rank. The rank set events remove doctrine appearance groups to prevent stale doctrine stats after a rank change.

## Signature support pulse

The Soulweaver's Champion pulse affects owned allies within 13 blocks. It grants Regeneration II for 130 ticks, Resistance II for 100 ticks and Absorption II for 85 ticks.

At Legendary rank the support radius expands to 16 blocks. The pulse grants Regeneration III for 180 ticks, Resistance II for 130 ticks and Absorption II for 120 ticks. The pulse is an ally-support action; it does not incorrectly count as a player spell or replace the necromancer's own progression.

## Rank visuals

- **Standard and Elite:** no persistent rank effect.
- **Champion:** soul motes emit from the core locator.
- **Legendary:** a halo effect emits from the halo locator.

The selectors now cover the standard Champion/Legendary variants and both Support doctrine variants. Existing core and halo locators remain present on all four rank meshes and all seven personal evolution meshes. Particle animation events and texture references remain covered by the rank-effects tests.

## Shared necromancer progression

The Soulweaver is included in the owned-entity registry and uses Arcane soul classification. Kills by an owned Soulweaver use the same necromancer soul/XP grant helper as player kills. Projectile attribution resolves to the projectile owner first; rewards for offline owners are queued and restored when they return. Permanent Soulweavers also retain their separate individual kill and combat-XP service record.

## Verification boundary

Completion tests cover summon registration/cost, Arcane classification, Support role, flight and owner-follow integration, all standard rank stats, Grave Cantor/Soul Shepherd event and variant wiring, rank-stat preservation, six personal evolution marks, Champion/Legendary support pulse values, shared owned-kill progression, visual selectors, render-controller geometry indices and locators across all 11 meshes.

CI and Android add-on validation are static checks. They do not replace live Bedrock Android testing for flight navigation, ally selection, support effect application/timing, particle alignment or mobile performance.
