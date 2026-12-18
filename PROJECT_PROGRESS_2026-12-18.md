# Gravebound Project Progress — 2026-12-18

## Active workstream: Legendary Executioner v63 B — Primal Sovereign

### Frozen selected model
- Character: v60 B Primal Sovereign, 49 bones / 262 cubes, 512×512 texture.
- Weapon: v63 Greatblade, separate 8 weapon bones / 762 cubes, 512×512 texture.
- Geometry, character texture and Greatblade texture are frozen. No redesign/recolour is part of animation refinement.
- Right-hand anchor: `rightItem`, child of `calamity_right_hand`, pivot [7.7,18.3,-3.4].
- The frozen left-hand pivot cannot naturally reach the short Greatblade grip; keep a right-hand carry and do not force a two-hand pose.

### Pass 04 runtime result — rejected
The user imported Pass 04 into Minecraft and reported that the Greatblade remained idle, the body had no substantial visible animation (only a faint intermittent sphere/pulse near the leg was noticed), and the effects looked glitchy/unrefined. Pass 04 is rejected as a presentation failure; its static audit did not predict actual visual quality.

### Pass 05 — weapon-driven presence + host-rig blade magic
- Installable add-on: `Primal_Sovereign_v63_Pass_05.mcaddon` (BP/RP 1.0.4).
- Complete source: `Primal_Sovereign_v63_Pass_05_Source.zip`; separate BP/RP MCPACKs included.
- Adds a 2.4s one-shot Sovereign Reveal, then a 5.2s weighted presence loop. The right arm chain drives the host `rightItem` anchor so the separate Greatblade follows the animated hand; this is a presentation flourish, not a combat/damage animation.
- Moves blade particle emission to three new non-rendering host `rightItem` locators (guard, soulflow, tip), avoiding dependence on attachable particle locators. Adds a custom 64×64 tapered violet/cyan blade-wisp sprite and improves bounded particle readability.
- Preserves all body and Greatblade cubes, both original base textures, the separate attachable architecture, and the exact right-hand anchor. Only three locator metadata entries were added to the host body geometry.
- Static audit: 40 checks passed, 0 failures. Exact entity/item/attachable/geometry/render-controller chain, copied skeleton fields, parent graph, anchor rebasing, animation targets, loop seam, reveal-to-idle continuity, particle aliases/locators, texture identity, archive CRC and SHA-256 checked.
- Package SHA-256: `3eb8dce73328202bdf0ea41b8b38386d5f35dc5d50a1df78081cf940bb578666`.
- Source ZIP SHA-256: `44f28f22d1812fc6c893aaf446f236418f0f9e3eff3e4c2b04d405d47915c367`.
- BP MCPACK SHA-256: `57d4920484a549cdb0c7b0c916380ce9df3187cc60747c47406b17fbafbbca50`.
- RP MCPACK SHA-256: `38e692f9b138cb5df29863838c1367e0dfd46056946d4e8aa091307bb18f80e4`.
- Static only: Blockbench GUI import and Minecraft runtime were not performed. Actual animation playback, weapon follow-through, particle appearance, clipping, Content Log and Android performance remain unverified.

### Pass 01 — attachable + first idle
- Separate hand attachable and initial 3.6-second loop created.
- User reported the animation was effectively not visible and the weapon looked static.

### Pass 02 — visible idle + vanilla particles
- Rewired the idle directly through the client entity's animation script and added a basic arcane effect pass.
- Still a foundation; did not fully deliver the legendary magical presence the character requires.

### Pass 03 — Sovereign Presence foundation
- 5.2-second body presence animation across 21 existing bones.
- Separate 2.6-second Greatblade soul-channel pulse.
- Seven custom particle emitters: soul motes, crown wisp, chest ring pulse, eye cinders, foot grave ash, Greatblade channel wisp and sparks.
- Five 64×64 particle sprites. Original body and Greatblade textures remain byte-identical.
- **Defect found:** the chest animation triggered the short particle alias `core_pulse`, but the body client entity had no `core_pulse` mapping.

### Previous build — Pass 04: Legendary Presence refinement + alias correction (runtime rejected; superseded by Pass 05)
- Installable add-on: `Primal_Sovereign_v63_Pass_04.mcaddon` (BP/RP 1.0.3).
- Source package: `Primal_Sovereign_v63_Pass_04_Source.zip`.
- Added the missing client-entity alias: `core_pulse: gravebound:primal_sovereign_core_pulse`. Audits now validate all effect aliases across animation timelines and controllers, both for the body and attachable.
- Strengthened the sovereign idle: chest/torso breathing, deliberate head presence, jaw tension, shoulder/forearm/hand settling, flowing mantle and articulated tail counterbalance.
- Chest core reaches a 1.13 scale pulse; the expanding Blood Omen ring is larger and lasts longer.
- Crown wisps, soul motes, eye cinders and Greatblade channel wisps are more legible, with a summed steady-emitter cap of 21.
- Body remains 49 bones / 262 cubes; Greatblade attachable 57 total bones / 1,024 cubes. The original v60 and v63 textures are byte-identical to the selected source.
- Summon: `/summon gravebound:primal_sovereign_legendary_preview ~ ~ ~`.

### Pass 04 static audit
- 24 JSON files parse.
- BP/RP manifests and dependency match at [1,0,3].
- Entity/item/equipment/attachable/render-controller/geometry references resolve.
- Body and weapon rigs have unique bones, resolved parent links and acyclic hierarchies.
- Cube dimensions are positive and finite; UVs fit the 512×512 atlases.
- All body and weapon animation targets resolve.
- All particle aliases referenced by animation timelines and controllers resolve; every locator exists.
- Seven emitters contain one valid shape component each; five particle textures are 64×64.
- Original body/weapon texture hashes match selected source.
- BP MCPACK, RP MCPACK, outer MCADDON and source ZIP CRC checks pass.

### Downloads
- [Pass 04 installable add-on](sandbox:/mnt/data/Primal_Sovereign_v63_Pass_04.mcaddon)
- [Pass 04 complete source ZIP](sandbox:/mnt/data/Primal_Sovereign_v63_Pass_04_Source.zip)
- [Pass 04 static audit](sandbox:/mnt/data/Primal_Sovereign_v63_Pass_04_STATIC_AUDIT.json)

### GitHub records
- [Pass 04 release record](source/releases/legendary_executioner_primal_sovereign_v63_pass_04/)
- [Pass 04 alias correction](source/releases/legendary_executioner_primal_sovereign_v63_pass_04/PASS_04_ALIAS_CLOSURE_PATCH.json)
- [Animation and rig design](source/docs/LEGENDARY_EXECUTIONER_PRIMAL_SOVEREIGN_V63_ANIMATION_DESIGN.md)
- [Project timeline](PROJECT_TIMELINE.md)

### Runtime boundary and next gate
Blockbench GUI import and Minecraft Bedrock runtime have not been performed for Pass 05. Actual reveal/idle playback, Greatblade follow-through, particle appearance, culling/clipping, Content Log and Android performance are unverified. User-side Bedrock review of Pass 05 is the next gate. Do not begin locomotion/combat animation or call the presentation approved until the user confirms the in-game result.

### Pass 05 release-integrity recheck — 2026-12-18
- Independently reopened and CRC-tested the installable Pass 05 MCADDON and standalone BP/RP MCPACKs; all three archives pass.
- Rechecked BP/RP version 1.0.4 and dependency UUID/version, BP/RP entity identifier, attachable-to-item identifier, copied host rig and rightItem parent/anchor, all body/weapon animation bone references, controller/timeline particle aliases, and locator references.
- 24 grouped static release-integrity checks passed; 0 failed. This is source/package closure, not a runtime or visual test.
- Found and corrected a release hygiene defect: the original Pass 05 source ZIP accidentally included stale Pass 04 audit and binary archives. The cleaned ZIP contains no Pass 04 files.
- Cleaned source ZIP SHA-256: `3d55b800e682ca23bc7d47e2c8b8a7fd80160caece2d9d9da1bf4679bf36ca20`.
- The MCADDON/BP/RP package bytes were not changed by this source-archive cleanup. Minecraft runtime, Blockbench GUI import, weapon follow-through, particle rendering, clipping, Content Log and Android performance remain unverified.
- GitHub record: `source/releases/legendary_executioner_primal_sovereign_v63_pass_05/`.
