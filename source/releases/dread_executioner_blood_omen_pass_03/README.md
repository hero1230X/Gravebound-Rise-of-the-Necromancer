# Gravebound — Dread Executioner Blood Omen Pass 03

## Improvements over Pass 02
- Both presentation controllers now use one stable state. Particle emitters loop internally; unnecessary controller state cycling was removed.
- Halberd head effect expanded from four front-side anchors to eight anchors: four on the front face and four paired behind it. The shaft/grip remains clear.
- Each weapon emitter is capped at two particles and 1.1 particles/s. Across eight anchors the maximum is 16 weapon particles. Body aura remains capped at 20.
- Native Blockbench halberd source in the delivered source ZIP contains matching rear locator groups.

## Preserved
- Frozen Concept 30 Executioner body and atlas.
- Halberd's 44 visible cubes, UVs, texture, approved -31.09731° diagonal orientation and dynamic item-slot binding.
- Existing cloth-only 2.8-second idle.

## Limits
- The coating remains a particle-based translucent effect, not a continuous solid shell or emissive shader.
- No swing trail is added until a proper attack animation is authored.
- Bedrock attachable locator behaviour and all visuals require in-game validation; Blockbench application import and Minecraft runtime testing were not performed.

## Install
Import `Gravebound_Dread_Executioner_Blood_Omen_Pass_03.mcaddon`; disable older copies of the same progression packs first and activate both packs.

Summon: `/summon gravebound:dread_executioner_champion_preview`
