# Gravebound Project Progress — 2026-12-18

## Active workstream: Legendary Executioner v63 B — Primal Sovereign

### Selected source
- Chosen source package: `Legendary_Executioner_v63_B_Primal_Sovereign_Blockbench_Files.zip`.
- Character: v60 B Primal Sovereign, 49 bones / 262 cubes, 512×512 atlas.
- Weapon: v63 Greatblade, separate 8-bone geometry / 762 cubes, 512×512 atlas.
- The selected candidate is frozen during animation and attachment work.

### Completed milestone — Pass 01: Greatblade attachable + Sovereign idle
- Built isolated Bedrock BP/RP preview: `Primal_Sovereign_v63_Pass_01.mcaddon`.
- Preview summon: `/summon gravebound:primal_sovereign_legendary_preview ~ ~ ~`.
- Separate item and attachable: `gravebound:primal_sovereign_greatblade_v63`, mainhand.
- Copied exact v60 49-bone host skeleton into attachable. Weapon mesh root is first and intentionally references `rightItem`, which is child of `calamity_right_hand` at [7.7,18.3,-3.4]. All weapon cube origins and explicit pivots were rebased by the exact anchor.
- Combined attachable: 57 bones / 1,024 cubes.
- Added 3.6-second looping idle targeting 12 torso/head/jaw/mantle/rear-cloth/tail bones. Arms, hands and `rightItem` are untouched during idle.
- Static checks pass: 15 JSON files, identifier and texture/geometry/render-controller references, BP→RP dependency, copied host skeleton, unique bones, resolved parents and acyclic graph, positive cube dimensions, finite coordinates, UV bounds within 512×512, texture byte identity, animation/controller references, BP/RP package CRC and nested MCADDON CRC.
- MCADDON SHA-256: `0b97b1b0bfdb526f565dbd09cb05c21ad62ceb7b4c3a01739b50eb396e4edce5`.
- Source ZIP SHA-256: `8becd7f62427085edd5f0f8a5794897df87c271f2b84891861e7269e84ca481f`.

### Grip correction
The left-hand pivot [-7.4,18.3,-1.8] cannot naturally reach the short v63 Greatblade grip at the right-hand anchor [7.7,18.3,-3.4]. A fake two-handed reach would require changing the frozen body/weapon or creating an implausible pose. Pass 01 therefore uses a stable right-hand carry. Do not force a left-hand support animation.

### Next acceptance gate
- User-side Android Bedrock import and review: body visibility, Greatblade appearance in right hand, hand-following, idle playback, clipping/culling, Content Log.
- If needed, direct mainhand item assignment will isolate attachable rendering from automatic loot-table assignment.
- After runtime feedback, proceed to walk/run, then Greatblade sweep and Sovereign's Sentence overhead action, using the right-hand carry. Effects/trails come after verified blade path.
- Add hurt/death after the main attack set.

### Verification boundary
Blockbench GUI import and Minecraft Bedrock runtime have not been performed. Greatblade hand-following, visual alignment, Content Log and Android performance remain unverified. Pass 01 is a static-pass runtime-review candidate, not runtime-approved.

### GitHub
- [Pass 01 release record](source/releases/legendary_executioner_primal_sovereign_v63_pass_01/)
- [Pass 01 animation design](source/docs/LEGENDARY_EXECUTIONER_PRIMAL_SOVEREIGN_V63_ANIMATION_DESIGN.md)
- [Project timeline](../PROJECT_TIMELINE.md)

GitHub includes text BP/RP configuration, animation/controller, attachable definition, audit and hashes. Binary geometry/textures and the installable archives are delivered separately in this conversation.
