# Void Revenant — Veilbound Curator / Veil Rift

## Encounter and discovery

The Void Revenant is discovered through the existing **Veilbound Reliquary** natural crypt, not a new structure. Its named keybearer is already configured as **Veilbound Curator**. The unlock is awarded when that specific keybearer dies in a crypt whose style is the Veilbound Reliquary (style 1).

Discovery credit belongs to either the player dealing the killing blow or the owner of an attacking entity tagged gb_owned. Projectile owner is resolved when exposed by Bedrock. The discovery persists in exoticDiscoveries and unlocks the permanent summon. The existing Grave Key drop remains intact.

## Grimoire binding

Void Revenant requires Reaper rank (3), Ritual Tier 3, 195 mana, 7 Arcane Souls, 8 Void Souls and 4 Ancient Souls. It cannot be summoned as a temporary reinforcement. Its base and Elite / Champion / Legendary variants remain those already defined in the entity JSON.

## Signature ability — Veil Rift

The owned Void Revenant is explicitly switched to its allied target profile during owner binding; wild keybearer player-targeting is not retained after recruitment. It periodically tears open a rift toward the nearest hostile formation:
- It safely relocates a small number of nearby owned allies to validated landing points around the priority enemy, using existing legion navigation clearance checks and block-safe teleport.
- The number of allies and rift radius scale with rank.
- Enemies around the rift are pulled toward its centre, slowed and weakened; Legendary rifts also deal modest magic damage.
- Paired void-rift / void-collapse effects, boundary rings, a linking line and an impact sound communicate the spatial tear.
- A dedicated cooldown prevents the rift from firing on every normal ability pulse.

The ability is executed only for an owned legion bearer by the existing owned-legion ability scheduler. Wild crypt keybearers do not gain the recruitable support behavior.

## Rank and visual completion

| Rank | Health | Attack | Movement |
|---|---:|---:|---:|
| Base | 112 | 16 | 0.290 |
| Elite | 155 | 19 | 0.302 |
| Champion | 204 | 24 | 0.313 |
| Legendary | 275 | 29 | 0.331 |

Champion / Legendary Veil Stalker and Riftblade variants retain the matching rank statistics. The Void Revenant is a Skirmisher and uses the Veil Stalker / Riftblade doctrine paths; incompatible doctrine groups are not applied.

The eight rank and doctrine meshes plus seven personal-evolution meshes contain four dedicated locator anchors each: `rift_core`, `veil_crown`, `rift_fin_left`, and `rift_fin_right` (60 locator placements total). Six personal-evolution marks remain separate from Champion / Legendary doctrine variants. The Veil Rift uses the existing void-rift and void-collapse particles, safe navigation clearance, and block-checked teleportation.

## Validation boundary

Regression coverage includes encounter mapping, player / owned-undead discovery credit, offline discovery persistence, summon gating, rank statistics, doctrine event registration, same-owner ally selection, player / ally exclusion from hostile targets, safe teleportation, all 15 geometry definitions, 60 locator placements and six evolution marks. Source Validation, package validation and live Android gameplay must be reported separately; Bedrock runtime / Android gameplay remains outstanding until manually tested.
