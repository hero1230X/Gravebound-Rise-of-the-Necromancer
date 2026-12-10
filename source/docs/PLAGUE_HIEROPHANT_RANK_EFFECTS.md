# Plague Hierophant rank effects

## Existing role
Plague Hierophant is a ranged plague caster with a beaked mask, censer, plague staff, bells, halo, and drifting cloud. This visual pass does not change its projectile, targeting, attack cadence, damage, collision dimensions, rank values, or evolution behavior.

## Rank effects
- Standard and Elite: no persistent rank aura.
- Champion: restrained violet soul motes pulse from the censer and plague staff, emphasizing the unit's ritual focus.
- Legendary: a richer spectral miasma flickers around the halo, censer, and staff, with a slower cadence and slightly larger flame motes.
- Champion effects cover the Champion, Champion Soul Sniper, and Champion Bone Ballista variants.
- Legendary effects cover the Legendary, Legendary Soul Sniper, and Legendary Bone Ballista variants.

## Implementation
- Added dedicated censer, staff, and halo locators to all four rank geometries and all seven evolution geometries.
- Added two low-count particle definitions using existing Soul Mote and Wraith Flame textures.
- Added looping Champion and Legendary particle-event animations and variant selectors.
- Added regression tests for selectors, locator coverage, particle event routing, texture paths, and preservation of the existing ranged role.
- Preserved the behavior entity, shulker-bullet projectile, targeting, attack cadence, rank statistics, and existing animations.

## Acceptance still required
Static source validation does not prove Bedrock runtime rendering. Minecraft Bedrock Android testing is required to confirm locator alignment, particle visibility, animation timing, and mobile performance.
