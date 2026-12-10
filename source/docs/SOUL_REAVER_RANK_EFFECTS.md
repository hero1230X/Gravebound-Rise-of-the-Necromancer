# Soul Reaver rank effects

## Existing role
Soul Reaver is a mounted undead melee executioner. It uses a dedicated rider-and-steed model, a scythe attack animation, walk navigation, owner following, hunting mode, doctrine variants, and six evolution marks. This visual pass does not change its combat behavior or add a new ability.

## Rank effects
- Standard and Elite: no persistent rank aura.
- Champion: restrained violet soul motes pulse from the chest reliquary, with occasional sparks at the scythe.
- Legendary: a stronger but low-count spectral flame shimmer alternates between the reliquary and scythe.
- Champion effects also cover Champion Ravager and Champion Oathbreaker variants.
- Legendary effects also cover Legendary Ravager and Legendary Oathbreaker variants.

## Implementation
- Added dedicated reliquary and scythe locators to all four rank geometries and all seven evolution geometries.
- Added two low-count particle definitions using existing Soul Mote and Wraith Flame textures.
- Added looping particle-event animations and rank-variant selectors.
- Added regression tests for selectors, locators, event routing, particle texture paths, and preservation of the existing mounted melee role and rank variants.
- Preserved the behavior entity, rank statistics, doctrine values, evolution marks, and existing animations.

## Acceptance still required
Static source validation does not prove Bedrock runtime rendering. Minecraft Bedrock Android testing is still required to confirm locator alignment, particle visibility, mounted animation timing, and mobile performance.
