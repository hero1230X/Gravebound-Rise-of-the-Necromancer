# Gravebound — Dread Executioner Blood Omen Pass 02

## Visual identity
- Signature palette: Executioner Crimson `#681D2B`, Blood Red `#A93643`, Pale Bloodlight `#E18A83`, Blackened Garnet `#21171D`.
- Added a restrained close-fitting crimson body aura using a low-density entity-AABB surface emitter (12 particles/s, cap 20).
- Added a faint crimson particle veil around the halberd's attacking head, with brighter edge-localized accents at four dedicated locators. The shaft/grip is deliberately untouched.
- Halberd geometry receives four non-rendering locator anchors only; all 44 visible cubes, texture, diagonal rotation and attachment binding are preserved.
- Updated the native Blockbench halberd project with matching locator groups.
- Kept the existing 2.8-second cloth-only idle animation and frozen Champion body.

## Deliberate limits
- This is a particle-based magical coating illusion, not a physically opaque shell or emissive shader.
- The crimson swing trail is not implemented because there is no authored attack animation yet.
- No armour recolour, body redesign, weapon mesh/UV changes, attack AI, damage logic or finisher logic.
- No Blockbench application import or Minecraft runtime test was performed.

## Install
Import `Gravebound_Dread_Executioner_Blood_Omen_Pass_02.mcaddon`; remove/disable older progression packs first and activate both packs.

## Summon
`/summon gravebound:dread_executioner_champion_preview`

Static validation passed 29/29 checks. See STATIC_AUDIT.md.