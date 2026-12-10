# Grave Lancer — rank effects

This pass adds rank-specific visual effects to the existing mounted lancer without changing its entity identifier, attack behavior, damage, doctrine groups, four rank meshes, or seven evolution meshes.

## Rank presentation

- **Standard:** no persistent effect.
- **Elite:** no persistent effect.
- **Champion:** a narrow soul-violet spark at the lance tip, reinforcing the unit's focused charge weapon.
- **Legendary:** a subtle violet afterimage trailing from the mount's rear while moving. The effect is movement-gated and uses a low particle count for mobile performance.

Champion selectors cover variants 2, 10, and 11. Legendary selectors cover variants 3, 30, and 31.

## Model attachment

The lance-tip locator is attached to the lance bone, and the wake locator is attached to the mount body. Both are added to all four rank geometries and all seven evolution geometries, avoiding root-centered particle placement.

## Validation boundary

Regression tests cover variant mappings, particle aliases, animation event references, existing particle textures, and all eleven locator placements. Static CI and package validation cannot confirm exact in-game alignment, particle rendering, or Android performance; those still require Bedrock runtime testing.
