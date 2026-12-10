# Crypt King — Champion and Legendary Rank Effects

## Design
The Crypt King receives a royal soul-core treatment that follows the shared charcoal, dark-metal and restrained violet palette. Champion emits compact violet soul motes from the throne-ribcage core and crown. Legendary adds pale violet sigil pulses across the crown and paired royal pillars. Standard and Elite receive no persistent rank aura.

## Coverage
- Champion variants: 2, 12 (Bastion), 13 (Grave Sentinel).
- Legendary variants: 3, 32 (Bastion), 33 (Grave Sentinel).
- Four dedicated locators on all 15 geometry definitions (60 placements), including evolution and specialist forms.
- Two particle definitions reuse existing soul_mote and grave_sigil textures.
- Behavior-pack entity data, combat values, rank variants and geometry mappings are preserved.

## Verification
Static JSON, locator, selector, animation, texture and rank/combat regression checks are included. Run the Python test suite and verify in Minecraft Bedrock on the target Android device before release.
