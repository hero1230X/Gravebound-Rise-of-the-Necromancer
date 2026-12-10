# Soul Colossus — rank effects

The Soul Colossus retains its monolithic, rune-caged stone construct identity. This pass adds rank-readable soul effects without turning it into a skeleton or changing its existing combat values, movement, evolution overlays, or doctrine forms.

- **Standard:** no persistent aura.
- **Elite:** no persistent aura.
- **Champion:** restrained violet soul motes rise from the rune cage.
- **Legendary:** a stronger, slow spectral gravity shimmer alternates between the rune core and crown.
- Champion and Legendary effects also cover the existing Bastion and Grave Sentinel variants through their variant IDs.
- All eight rank/doctrine geometries receive stable rune-core and crown locators.
- Particle counts, sizes, and emission cadence are intentionally conservative for Bedrock mobile performance.

The client entity uses `query.is_variant(...)` to select rank effects. The release gate now explicitly permits this entity-context query and includes a regression test. Static validation cannot confirm locator alignment, particle appearance, or mobile performance; those still require Minecraft Android testing.
