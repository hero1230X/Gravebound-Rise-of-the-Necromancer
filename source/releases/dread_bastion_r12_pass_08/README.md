# Dread Bastion R12 — Particle Lifetime Hotfix (Pass 08)

## Fix
Corrected the Warding Veil particle component key from the invalid `minecraft:emitter_lifetime_loop` to the documented Bedrock component `minecraft:emitter_lifetime_looping`. Existing active_time (1.28s), sleep_time (0.0s), particle rate, 36-particle cap, texture, tint, entity-AABB surface emission, and all other effect settings are unchanged.

Synchronized BP/RP pack versions to 1.0.6. No model, geometry, equipment, animation, entity, or gameplay changes.

## Validation
- Particle JSON parses.
- Exactly one recognized looping emitter lifetime component is present.
- Active/sleep timing and unrelated particle component values are preserved.
- Both packs and combined add-on pass ZIP CRC checks.
- All JSON files inside both packs parse.

**Runtime status:** Not yet tested in Minecraft. Import Pass 08, remove/disable the old Pass 07 pair to avoid duplicate pack identifiers, then recheck the Content Log and aura rendering.
