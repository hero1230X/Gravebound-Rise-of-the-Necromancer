# Gravebound v2.42.29 — Wraith Soul Executioner

## Redesign
- Replaced the lantern-led silhouette with an armoured spectre: sealed mask, recessed soul core, asymmetrical pauldron, caster gauntlet, mantle spines and flowing veil.
- Rebuilt default, elite, champion, legendary, doctrine and seven evolution model variants.
- Added a dedicated eight-palette material atlas and reassigned Wraith UVs.
- Added aim, charge and fire animations driven by synced entity properties.

## Combat
- Reclassified Wraith as artillery in tactical role selection.
- Removed melee attack behavior and close-range rank pulse damage.
- Added charged Soul Ray hitscan with entity/block ray tests, cover occlusion, rank-scaled magic damage, slow, particles and impact audio.
- Added target-facing rotation and floating artillery spacing.
- Preserved the Wraith identifier and existing summoning, owner, progression, hunting and evolution systems.

## Validation
- Added Wraith-specific geometry, atlas, animation and combat regression tests.
- CI and Android runtime results must be recorded separately.