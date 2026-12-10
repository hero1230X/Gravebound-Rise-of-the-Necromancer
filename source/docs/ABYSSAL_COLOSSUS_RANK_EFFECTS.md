# Abyssal Colossus — Champion and Legendary Rank Effects

## Design
The Abyssal Colossus receives deep-sea soul energy: Champion emits restrained blue-teal motes from its leviathan core and maw; Legendary adds luminous abyss sigil pulses across the crown fins, dorsal spines, maw and core. Standard and Elite retain their existing appearance without persistent rank effects.

## Coverage
- Champion variants: 2, 20 (Harbinger), 21 (Plague Oracle).
- Legendary variants: 3, 40 (Harbinger), 41 (Plague Oracle).
- Four dedicated locators on all 15 geometry definitions (60 placements), including seven evolution forms and four doctrine-specific models.
- Two particle definitions reuse existing soul_mote and grave_sigil textures.
- Behavior-pack entity data, attack damage, rank variants, loot and geometry mappings are preserved.

## Verification
Static JSON parsing, locator, selector, animation, texture and combat/rank regression checks are included. Run the Python test suite and verify in Minecraft Bedrock on Android before release.
