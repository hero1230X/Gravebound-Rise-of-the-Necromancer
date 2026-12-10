# Grave Arcanist rank effects

## Design
- Standard and Elite: no persistent rank aura.
- Champion: restrained soul-violet motes emitted from the existing chest soul core.
- Legendary: a slower, brighter sigil shimmer emitted from the overhead casting sigil.
- Effects are variant-gated for base Champion/Legendary forms and existing Soul Sniper / Bone Ballista doctrine variants.

## Implementation
- Added stable soul-core and sigil locators to all four rank geometries and all seven personal evolution geometries.
- Added two low-count particle definitions using existing Gravebound particle textures.
- Added dedicated looping particle animations and client selectors.
- Preserved the Grave Arcanist entity identifier, shulker-bullet ranged attack, combat values, AI, rank/evolution mapping, and existing animations.

## Acceptance still required
Static checks do not prove exact in-client particle alignment, rendering, timing, or mobile performance. Verify those in Minecraft Bedrock Android and inspect the Content Log.
