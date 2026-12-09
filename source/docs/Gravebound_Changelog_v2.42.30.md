# Gravebound v2.42.30 — Crypt Guardian ward refinement

## Visuals
- Regrades the active 256×256 Crypt Guardian rank/evolution texture set into the shared Gravebound charcoal, weathered-iron, burial-leather, tarnished-bronze and restrained soul-violet palette.
- Uses separate Standard, Elite, Champion and Legendary material atlases while preserving the existing active rank meshes and seven evolution meshes.
- Keeps the Crypt Guardian's armoured ossuary silhouette; does not swap in the unused legacy quadruped models.

## Rank effects
- Adds a chest-core locator to all 11 active rank/evolution meshes.
- Adds a low-count, continuous Champion soul-ward mote effect and a stronger Legendary violet ward-flame effect.
- Standard and Elite remain free of rank auras.
- Replaces the ascended Crypt Guardian's bone-shard pulse visual with soul-violet effects; defensive gameplay values are unchanged.

## Validation
- Adds source regression tests for atlas paths/dimensions, mesh locators, rank gates and particle references.
- Static/CI checks do not replace Minecraft Bedrock Android runtime testing.
