# Gravebound — Dread Executioner Blood Omen Pass 03

## Improvements over Pass 02
- Both presentation controllers use one stable state. Particle emitters loop internally; unnecessary controller state cycling was removed.
- Halberd head effect expanded from four front-side anchors to eight anchors: four on the front face and four paired behind it. The shaft/grip remains clear.
- Each weapon emitter is capped at two particles and 1.1 particles/s. Across eight anchors the configured maximum is 16 weapon particles. Body aura remains capped at 20.
- Native Blockbench halberd source in the delivered source ZIP contains matching rear locator groups.

## Preserved
- Frozen Concept 30 Executioner body and atlas.
- Halberd's 44 visible cubes, UVs, texture, approved -31.09731° diagonal orientation and dynamic item-slot binding.
- Existing cloth-only 2.8-second idle; only the four cloth/mantle bones are animated.

## Technical confidence review
- The controller/effect architecture is consistent with Bedrock's documented model: particle effects are started by controller state entry and can loop through their emitter definition. A stable state avoids needless state cycling.
- Attachables support their own geometry, animations, particle-effect aliases and animation scripts; the weapon coating is therefore implemented on the attachable rather than baked into the body.
- The full chain still needs runtime confirmation: entity client definition → controller → attachable → locator aliases → particle effect.
- Known visual risk: the body aura uses the entity AABB surface, while the collision width (1.6 blocks) is wider than the visible model (about 1.055 blocks). Some motes may sit outside the armour silhouette. This is a theoretical mismatch, not a confirmed runtime defect. Do not change collision dimensions solely to conceal it.
- Eight weapon anchors are paired front/rear, but whether attachable locators render and follow correctly must be checked in the target Bedrock build.

## Preserved package details
- BP/RP version: 1.0.12.
- Static validation: 58 production JSON files parsed; 34/34 recorded assertions passed.
- Archive CRCs passed; the MCADDON's embedded BP/RP match the standalone packs byte-for-byte.
- SHA-256 values are recorded in `SHA256SUMS.txt`.

## Limits
- The coating remains a particle-based translucent effect, not a continuous solid shell or emissive shader.
- No swing trail is added until a proper attack animation is authored.
- Blockbench application import and Minecraft runtime testing were NOT performed. Do not interpret static validation as visual/runtime proof.

## Install
Import `Gravebound_Dread_Executioner_Blood_Omen_Pass_03.mcaddon`; disable older copies of the same progression packs first and activate both packs.

Summon: `/summon gravebound:dread_executioner_champion_preview`
