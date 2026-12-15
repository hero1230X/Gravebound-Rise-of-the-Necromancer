# Gravebound — Current Workstream Pointer
Updated: 2026-12-15

## Active workstream: Dread Executioner — Blood Omen presentation

**This is the active creature task. Do not switch to Dread Bastion unless the user explicitly redirects the work.** Dread Bastion is a separate Champion and its approved R11/R12 work is a preserved, distinct workstream.

### Authoritative baseline
- Latest Executioner presentation build: **Blood Omen Pass 03**.
- Entity: `gravebound:dread_executioner_champion_preview`.
- Frozen body: approved Concept 30. Do not redesign, recolour, resize or replace it.
- Weapon: separate Dread Executioner Halberd attachable; preserve its approved 44-cube mesh, texture/UVs, diagonal Z orientation `-31.09731°`, dynamic item-slot binding and two-hand grip arrangement.
- Preserve the existing cloth-only 2.8-second idle on the four cloth/mantle bones.
- Pass 03 uses stable single-state body and weapon controllers; eight front/rear halberd-head locator anchors; weapon emitters capped at 1.1 particles/sec and two particles per anchor (configured max 16); body aura capped at 20 particles.
- Blood Omen palette: Executioner Crimson `#681D2B`, Blood Red `#A93643`, Pale Bloodlight `#E18A83`, Blackened Garnet `#21171D`.

### Exact next task
**The next unresolved visual task is to verify/refine the faint crimson coating across the entire halberd attacking head.** It must read as a subtle, continuous-looking translucent layer over the full striking head, not merely scattered floating specks, and must not spill onto or obscure the shaft/grip. Preserve the existing separate attachable architecture and front/rear locator approach.

The immediate gate is target-version Bedrock runtime evidence: inspect the attacking head from front, rear and side; confirm the locator particles render and follow the attachable; judge whether coverage reads across the complete head; check shaft/grip cleanliness, particle density and Android performance; capture the Content Log if warnings/errors occur. Do not claim this visual result is achieved from static JSON checks alone.

### Deferred work
- Do not add a swing trail until a proper attack animation is authored and connected.
- Do not change the body AABB aura solely because it might extend beyond the visible silhouette; this is a theoretical risk until observed.
- Do not alter the approved body, weapon mesh, UVs, grip, angle, attachable binding or locator architecture without a demonstrated fault and a targeted fix.
- Blockbench application import and Minecraft runtime remain separate verification gates.

### Workstream disambiguation
- **Dread Executioner** = current active task; Blood Omen crimson; separate two-handed halberd; Pass 03 baseline.
- **Dread Bastion** = separate defensive Champion; huge maul + Great Bulwark Shield; approved Armoured Warlord R11/R12; Pass 08 is its separate latest recorded package. Do not apply Bastion instructions or assets to the Executioner.
- **Bone Guard** = separate progression/test stream.
- When the user says “continue”, continue the active Executioner task above unless they name another stream.

### Pass 03 validation boundary
Pass 03: BP/RP 1.0.12; 58 production JSON files parsed; 34/34 static assertions passed; archive CRCs passed; embedded BP/RP matched standalone packs byte-for-byte. It was **not** Blockbench application-import verified or Minecraft runtime verified. The particle coating is not a solid shell or emissive shader.
