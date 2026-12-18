# Primal Sovereign v63 — Pass 02

This is a correction pass for the selected v60 B Primal Sovereign + v63 Greatblade. It preserves the body and weapon geometry and source textures. Pack version: BP/RP 1.0.1.

## What changed

1. **Animation invocation corrected.** The raw idle is explicitly called from the client entity's `scripts.animate` list as a direct animation alias. The first pass relied on a controller-to-animation alias chain; Pass 02 removes that extra dependency for the body idle.
2. **Idle motion made visible.** The first pass used rotations mostly below one degree. Since Bedrock rotations are degrees, these values were too subtle to read. Pass 02 uses visible torso, head, jaw, mantle, tail, shoulder, arm, forearm and hand movement.
3. **Weapon participates.** The right shoulder/upper arm/forearm/hand animate together, so the hand-parented Greatblade follows a restrained idle sway.
4. **Arcane presentation added.** Added locators for chest core, both eyes and Greatblade hilt. Ambient chest/eye effects and timed soul pulses / blade-trail sparks run alongside the body idle.
5. **Particle identifiers.** Uses vanilla Bedrock effects: obsidian glow dust, evoker spell, end rod and dragon breath trail. Particle aliases are bound in the client entity and triggered through animation/controller effects as documented by Microsoft.

## Test

Import `Primal_Sovereign_v63_Pass_02.mcaddon`, activate both packs, and summon:

```mcfunction
/summon gravebound:primal_sovereign_legendary_preview ~ ~ ~
```

Observe body motion, tail/mantle motion, Greatblade sway, chest pulse, eye sparks and hilt/blade particles. If any effect fails, check the Resource Pack Content Log and report the exact missing particle or animation identifier.

## Verification boundary

15 JSON files parse, animation bone names and particle locators resolve, direct animation and aura aliases are wired, and BP/RP/MCADDON/source ZIP CRC checks pass. This is **static validation only**. Bedrock runtime playback, particle rendering, weapon sway/clipping, Content Log and Android performance remain unverified.


## Local package

- Installable add-on: `Primal_Sovereign_v63_Pass_02.mcaddon` (BP/RP 1.0.1).
- Source archive: `Primal_Sovereign_v63_Pass_02_Source.zip`.
- Binary model/texture assets and archives are delivered in the ChatGPT conversation; GitHub stores the text configuration, animation, controller, audit and release notes.
