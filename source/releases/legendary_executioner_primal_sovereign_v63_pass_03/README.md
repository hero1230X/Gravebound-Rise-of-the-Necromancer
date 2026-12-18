# Primal Sovereign v63 — Pass 03: Sovereign Presence

**Chosen model preserved:** v60 B Primal Sovereign body + separate v63 Greatblade. Pass 03 is a presentation refinement, not a character redesign.

## What this pass adds

- A 5.2-second Sovereign Presence loop across 21 existing body bones: weighted chest breathing, measured head tracking, jaw tension, shoulder/arm settling, mantle movement and articulated tail counterbalance.
- A right-arm carry sway that lets the separate Greatblade follow the animated right-hand chain. The left arm remains a natural counterpose; no impossible two-hand reach is forced.
- A slow 2.6-second pulse on the Greatblade's dedicated soul-channel bone.
- Seven custom Bedrock particle emitters: rising soul motes, crown wisps, expanding chest-core sigil ring, eye cinders, faint foot-level grave ash, blade-channel wisps and blade sparks.
- Five custom 64×64 particle sprites in the restrained Blood Omen crimson, cold violet and ivory palette.
- New locators on crown, both feet, blade soul channel, blade tip and blade guard, while preserving the existing core, eye and hand locators.

## Preserved source

- Character: 49 bones / 262 cubes; original 512×512 texture byte-identical.
- Greatblade: 8 weapon bones / 762 cubes; original 512×512 texture byte-identical.
- Combined attachable: 57 bones / 1,024 cubes.
- BP/RP package version: 1.0.2; minimum engine [1,26,70].
- Summon: `/summon gravebound:primal_sovereign_legendary_preview ~ ~ ~`.

## Test

Import `Primal_Sovereign_v63_Pass_03.mcaddon`, enable both packs, and summon the preview. Watch for the Sovereign Presence body movement, heart-ring pulses, eye sparks, crown wisps, faint foot ash and Greatblade channel energy.

## Verification boundary

Static validation passed 24 JSON files, entity/item/attachable chains, BP→RP dependency/version matching, bone/parent integrity, animation aliases and target bones, particle aliases/locators and emitter-shape uniqueness, texture hashes, cube counts, and nested MCADDON/MCPACK CRCs.

**Not tested:** Blockbench GUI import, Minecraft Bedrock playback, particle rendering, real weapon follow-through, clipping/culling, Content Log, or Android performance. This is a runtime-review candidate, not runtime-approved.
