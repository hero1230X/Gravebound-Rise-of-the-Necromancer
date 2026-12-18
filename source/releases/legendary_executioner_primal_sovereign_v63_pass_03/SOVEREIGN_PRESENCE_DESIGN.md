# Sovereign Presence — visual and animation refinement

## Design target

The Primal Sovereign should read as a legendary undead sovereign even while idle: immense contained authority, a living Blood Omen core, a cold supernatural crown presence, and a weapon whose soul-channel is visibly awake. Avoid generic smoke spam, frantic bobbing, or uncontrolled particle clouds.

## Body animation

- 5.2-second loop.
- 21 existing bones animated.
- Weighted chest/pelvis breathing and a deliberate head scan.
- Small jaw tension and a controlled shoulder set.
- Right shoulder, upper arm, forearm and hand settle the Greatblade through the existing hand chain.
- Mantle and five-segment tail counterbalance the torso with delayed movement.
- Chest-core locator bone scales for a heartbeat pulse.

## Arcane body presentation

- Sparse soul motes rise from the chest core.
- A restrained crown wake rises from the crown locator.
- The chest heartbeat triggers a custom expanding crimson sigil ring.
- Both eyes emit brief cinder sparks at staggered points in the loop.
- Very faint violet grave ash drifts around the feet.

## Greatblade presentation

- Separate attachable remains parented to the existing `rightItem` anchor.
- A slow 2.6-second pulse affects only `blade_soul_channel`.
- Soul wisps travel along the channel; small sparks appear at the guard and blade tip.
- The blade remains geometry/texture-frozen. No swing trail is added before a combat swing path exists.

## Material and colour direction

- Body/weapon source textures remain unchanged.
- New effects use the established Blood Omen crimson, cold violet and ivory highlights.
- Soul motes and crown wisps are additive and low-count; foot ash uses low-alpha blending.
- Particle counts are explicitly capped to remain mobile-conscious.

## Rig constraint

The v60 left-hand pivot cannot naturally reach the v63 Greatblade's short handle. Pass 03 retains a right-hand carry and does not fake a two-handed grip.

## Acceptance boundary

Pass 03 is a static-valid runtime-review candidate. Minecraft Bedrock playback, Blockbench import, attachment movement, actual particle appearance, Content Log and Android performance remain to be confirmed by in-game testing.
