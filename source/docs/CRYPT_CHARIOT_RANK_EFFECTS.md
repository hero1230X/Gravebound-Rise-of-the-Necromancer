# Crypt Chariot rank effects

## Existing role
Crypt Chariot is a two-steed undead siege carriage with a coffin chassis, driver, rotating wheels, banner, and mounted launcher. Its behavior uses ranged attacks and the existing shulker-bullet shooter. This visual pass does not change targeting, attack intervals, projectile type, damage, collision dimensions, rank values, or evolution behavior.

## Rank effects
- Standard and Elite: no persistent rank aura.
- Champion: restrained violet soul motes pulse around the upper chassis sigil and launcher muzzle, suggesting a charged siege engine.
- Legendary: a stronger, low-count spectral wake pulses at the sigil and muzzle, with occasional effects at both wheel hubs.
- Champion effects also cover Champion Ravager and Champion Oathbreaker variants.
- Legendary effects also cover Legendary Ravager and Legendary Oathbreaker variants.

## Implementation
- Added four dedicated locators (sigil, launcher muzzle, left wheel hub, right wheel hub) to all four rank meshes and all seven evolution meshes.
- Added two low-count particle definitions using existing Soul Mote and Wraith Flame textures.
- Added looping Champion and Legendary particle-event animations and selectors.
- Added regression tests for selector coverage, locator coverage, event routing, texture paths, and preservation of the existing siege role.
- Preserved the behavior entity, projectile type, targeting, attack cadence, rank statistics, and existing animations.

## Acceptance still required
Static source validation does not prove Bedrock runtime rendering. Minecraft Bedrock Android testing is required to confirm locator alignment, launcher muzzle placement, wheel effects during movement, particle visibility, and mobile performance.
