# Primal Sovereign v63 — Pass 04: Legendary Presence Refinement

Pass 04 is a targeted presentation polish on the selected v60 B Primal Sovereign + v63 Greatblade. It does not redesign or recolour either model.

## Key correction

Pass 03's chest heartbeat timeline called the short particle alias `core_pulse`, but the client entity did not register that alias. Pass 04 adds the missing mapping to `gravebound:primal_sovereign_core_pulse`. The static audit now cross-checks every particle alias used by animation timelines and animation controllers against the client entity or attachable alias map.

## Legendary-presence refinement

- More deliberate chest/torso breathing and a stronger, still restrained sovereign head movement.
- Slightly stronger shoulder, forearm and hand settling so the hand-attached Greatblade has an identifiable idle cadence.
- Mantle and articulated tail counterbalance remain staggered; no frantic motion.
- The chest core now reaches a 1.13 scale pulse, accompanied by a clearer expanding Blood Omen ring.
- Crown wisps, soul motes and eye cinders are slightly more readable, but emitter particle counts stay explicitly capped.
- Greatblade soul-channel wisps are more visible and the dedicated channel pulse remains independent from the body animation.

## Preserved model

- Character: v60 B, 49 bones / 262 cubes, original texture bytes unchanged.
- Greatblade: v63, 8 weapon bones / 762 cubes, original texture bytes unchanged.
- Main-hand copied-host-skeleton attachable architecture and rightItem grip are unchanged.
- The left hand remains a natural counterpose; no impossible two-hand reach is introduced.

## Test

Import `Primal_Sovereign_v63_Pass_04.mcaddon`, enable both packs, then summon:

```mcfunction
/summon gravebound:primal_sovereign_legendary_preview ~ ~ ~
```

Look for the chest heartbeat ring, visible body presence loop, eye cinders, crown wisps, slow soul motes, grave ash and Greatblade channel energy.

## Verification boundary

Static validation includes JSON parse, manifests/dependency matching, animation target bones, particle alias closure (including timeline and controller references), particle locator resolution, attachment hierarchy, source texture hashes, UV bounds and nested pack CRCs. Blockbench GUI import and Minecraft Bedrock runtime have not been performed. Actual playback, particle rendering, visual clipping/culling, Content Log and Android performance remain unverified.
