# Gravebound v2.42.17 — locomotion, archer rig and Thrall texture pass

## Changes
- Added `minecraft:jump.static` to all 17 ground-moving undead definitions. The seven flyers retain flight navigation without a ground jump component.
- Reworked owner-follow assist to check actual velocity, add a distance-scaled bounded impulse, correct lateral drift, steer flyers vertically, and stand aside when nearby hostiles are present so combat AI owns movement.
- Reparented Bone Archer bow, string, and loaded arrow bones under `arm_bow` in base/evolution geometry and the geometry generator.
- Repainted the four 256×256 Skeletal Thrall UV atlases with differentiated aged bone, iron, leather, bronze, burial cloth, and evolution accents. Existing UV coordinates and texture paths are preserved.
- Added regression tests for jump components, follow steering, Bone Archer hierarchy, localization syntax, and texture-atlas detail.
- The current source registers only `en_US`; it is valid single-line key/value format. The Portuguese warnings in the supplied Creator Log were produced by the older v2.42.6 pack, not a Portuguese locale present in this current source tree.

## Verification boundary
Automated validation and package integrity do not substitute for Minecraft runtime testing. In-game follow/combat behaviour, Bone Archer placement, and final texture appearance still require checking in the Android client.
