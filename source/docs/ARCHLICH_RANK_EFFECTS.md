# Archlich Rank Effects

## Design
The Archlich is a hovering ranged spellcaster. Its persistent rank effects use its existing halo, crown-orb and staff silhouette, keeping the Gravebound charcoal/iron, dusk-cloth and restrained violet soul palette.

- Standard and Elite: no persistent particle aura.
- Champion: sparse violet soul motes rise from the crown orb and staff.
- Legendary: a brighter spectral sigil pulse travels between the halo, crown orb and staff.

## Coverage
Champion variants 2, 16 and 17 are covered; Legendary variants 3, 36 and 37 are covered. This includes the Soul Sniper and Bone Ballista specialist variants.

Three locators are added to all four base-rank geometries and all seven evolution geometries. Existing ranged attacks, projectile, rank statistics and entity behavior are not changed.

## Verification
The regression tests check selectors, all 33 locators, animation anchors, particle identifiers and texture paths, and preservation of the ranged role/rank values. Static JSON/geometry validation is performed at implementation time. In-game Bedrock validation remains required.
