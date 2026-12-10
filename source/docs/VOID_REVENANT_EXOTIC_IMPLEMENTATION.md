# Void Revenant — Veilbound Curator / Veil Rift

## Encounter and discovery

The Void Revenant is discovered through the existing **Veilbound Reliquary** natural crypt, not a new structure. Its named keybearer is already configured as **Veilbound Curator**. The unlock is awarded when that specific keybearer dies in a crypt whose style is the Veilbound Reliquary (style 1).

Discovery credit belongs to either the player dealing the killing blow or the owner of an attacking entity tagged gb_owned. Projectile owner is resolved when exposed by Bedrock. The discovery persists in exoticDiscoveries and unlocks the permanent summon. The existing Grave Key drop remains intact.

## Grimoire binding

Void Revenant requires Reaper rank (3), Ritual Tier 3, 195 mana, 7 Arcane Souls, 8 Void Souls and 4 Ancient Souls. It cannot be summoned as a temporary reinforcement. Its base and Elite / Champion / Legendary variants remain those already defined in the entity JSON.

## Signature ability — Veil Rift

The owned Void Revenant periodically tears open a rift toward the nearest hostile formation:
- It safely relocates a small number of nearby owned allies to validated landing points around the priority enemy, using existing legion navigation clearance checks and block-safe teleport.
- The number of allies and rift radius scale with rank.
- Enemies around the rift are pulled toward its centre, slowed and weakened; Legendary rifts also deal modest magic damage.
- Paired void-rift / void-collapse effects, boundary rings, a linking line and an impact sound communicate the spatial tear.
- A dedicated cooldown prevents the rift from firing on every normal ability pulse.

The ability is executed only for an owned legion bearer by the existing owned-legion ability scheduler. Wild crypt keybearers do not gain the recruitable support behavior.

## Validation boundary

Regression assertions cover the Veilbound Reliquary encounter mapping, owner-aware discovery, summon gating, safe ally teleportation and hostile disruption. The test has been added but not executed in a local test runner; Bedrock runtime / Android checks remain outstanding.
