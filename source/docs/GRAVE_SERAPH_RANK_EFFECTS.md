# Grave Seraph — Champion and Legendary Rank Effects

## Design
Grave Seraph uses a restrained celestial-soul treatment that fits the shared charcoal, tarnished-metal and violet soul palette. Champion emits small violet soul motes from its reliquary and halo. Legendary adds pale spectral sigil pulses that travel through the halo and upper wings. Elite and Standard remain visually unchanged by persistent rank effects.

## Coverage
- Champion variants: 2, 18 (Grave Cantor), 19 (Soul Shepherd).
- Legendary variants: 3, 38 (Grave Cantor), 39 (Soul Shepherd).
- Four anatomy-specific locators are present on all 15 geometry definitions: reliquary core, halo, left upper wing and right upper wing (60 locator placements).
- Two particle definitions reuse existing `soul_mote` and `grave_sigil` particle textures.
- Behavior-pack entity logic, rank stats, variant values, geometry mappings and textures are not intentionally changed.

## Verification
JSON parsing and static selector/locator/particle/texture/combat regression checks are provided in `tests/test_grave_seraph_rank_effects.py`. Run the Python test suite and verify in Minecraft Bedrock on the target Android device before release.
