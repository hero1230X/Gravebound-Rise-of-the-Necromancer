# Hollow King — Champion and Legendary Rank Effects

## Design
The Hollow King receives a void-sovereign treatment using the established charcoal, dark-metal and restrained violet soul palette. Champion emits compact violet soul motes from the throne-core and orbiting shards. Legendary adds pale spectral sigil pulses around the mask, broken crown, scepter and core. Standard and Elite remain free of persistent rank auras.

## Coverage
- Champion variants: 2, 20 (Harbinger), 21 (Plague Oracle).
- Legendary variants: 3, 40 (Harbinger), 41 (Plague Oracle).
- Four anatomy-specific locators on all 15 geometry definitions (60 placements), including all seven evolution forms and specialist variants.
- Two particle definitions reuse existing soul_mote and grave_sigil textures.
- Behavior-pack entity data, base attack damage, rank values and geometry mappings are preserved.

## Verification
Static JSON, locator, selector, animation, texture and combat/rank regression checks are included. Run the Python test suite and verify in Minecraft Bedrock on the target Android device before release.
