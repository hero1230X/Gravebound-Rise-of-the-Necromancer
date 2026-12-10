# Soulweaver rank effects

## Existing role audit
The current behavior entity defines a persistent flying undead with fly navigation and random flight. Its current component groups provide rank/doctrine stat variants and visual evolution marks; there are no healing, regeneration, or ally-support behavior components in this entity definition. This pass does not claim or add healing mechanics.

## Rank effect direction
- Standard and Elite: no persistent rank aura.
- Champion: low-count violet motes rising from the existing chest core.
- Legendary: restrained spectral flame shimmer around the existing halo.
- Champion/Legendary selectors also cover existing Ravager and Oathbreaker doctrine variants.

## Implementation
- Added core and halo locators to all four rank meshes and all seven evolution meshes.
- Added two low-count particle definitions using existing particle textures.
- Added looping animation events, client particle references, variant selectors, regression tests, and documentation.
- Preserved entity identifier, flight navigation, existing rank values, doctrine groups, evolution marks, and current animation set.

## Acceptance still required
Minecraft Bedrock Android testing is required to confirm locator alignment, particle rendering, animation timing, and mobile performance. Any future healing/support ability should be a separate behavior feature.
