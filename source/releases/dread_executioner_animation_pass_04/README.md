# Dread Executioner — Animation Pass 04

## Scope
Adds the first authored Champion animation layer: a restrained intimidating idle. The original cloth idle remains intact and runs alongside it.

## Animation behaviour
- 2.8-second seamless loop.
- Subtle torso breathing, neck counter-motion and a lowered, watchful head angle.
- Arms, hands and halberd remain in the approved two-hand ready pose.
- No body geometry, texture, UV, weapon mesh, pivot, grip, attachable binding, particle or locator changes.

## Preserved baseline
- Frozen Concept 30 body and atlas.
- Separate 44-cube halberd attachable and approved -31.09731 degree orientation.
- Dynamic item-slot binding and existing eight Blood Omen head locators.
- Existing cloth-only idle animation.

## Not included yet
- Halberd flourish.
- Heavy overhead execution attack.
- Swing trail, melee AI, damage or finisher logic.
These are subsequent animation milestones.

## Install
Import `Gravebound_Dread_Executioner_Animation_Pass_04.mcaddon`, disable the previous copy of the same BP/RP packs, and activate both packs.

Summon: `/summon gravebound:dread_executioner_champion_preview`

## Verification boundary
Static validation passed. Blockbench import and Minecraft Bedrock runtime were not performed. In-game review is required to judge the head angle, breathing read, arm/weapon stability and Android performance.
