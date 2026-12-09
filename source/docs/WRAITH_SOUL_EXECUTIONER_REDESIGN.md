# Wraith — Soul Executioner redesign

Status: implemented in the feature-branch build pipeline; release target v2.42.29.

## Design
- Armoured spectral executioner, Ranged Infantry / Spectral Artillery, Rank 2.
- Lantern silhouette reduced to a recessed caged chest core; sealed mask, asymmetric pauldron, caster gauntlet, mantle spines and long spectral veil.
- No exposed skeleton or generic skeletal knight treatment.

## Model and texture
- Dedicated 128×128 atlas with eight material colourways: base, elite, spectral, spectral exalted, royal, royal exalted, corrupted and corrupted exalted.
- Default, elite, champion, legendary, doctrine-specific and seven evolution geometry definitions share the new silhouette with variant ornaments and palette-row UVs.
- The gravebound:wraith identifier and existing summon, owner, progression, evolution, hunting and doctrine events are preserved.

## Soul Ray
- Charged server-side hitscan beam, not a separate projectile entity.
- Existing hostile/focus targeting and Bedrock Dimension entity/block ray queries are used; solid cover stops the beam.
- Wraith holds artillery distance, faces the target, aims, charges and fires from its gauntlet; the hit applies rank-scaled magic damage and a brief slow.
- Existing Soul Lance, Soul Arc, Soul Burst/mote particle assets and impact sound are reused. Wild and owned Wraiths update in loaded player-adjacent chunks.
- Old melee attack behavior and the close-range rank pulse damage are removed.

## Validation
- Added tests for geometry identifiers, atlas/UV bounds, client aliases, animation bone references and ranged-combat source.
- CI runs the full test suite, Mojang Creator Tools, the release gate and Android package build.
- Static validation does not replace a Minecraft test. Use the Android acceptance checklist in a copied world.