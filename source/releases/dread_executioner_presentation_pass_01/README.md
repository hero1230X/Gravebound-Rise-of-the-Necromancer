# Dread Executioner Presentation Pass 01

Based on the latest Progression 10 (1.0.9) source. Preserves the frozen Concept 30 body and atlas, separate 44-cube halberd and atlas, and approved diagonal weapon orientation.

Changes:
- Halberd remains a separate attachable, using `q.item_slot_to_bone_name(context.item_slot)`.
- Tightened halberd visible bounds to 2.4 × 2.0 with conservative padding based on transformed mesh bounds; no mesh transform changes.
- Added a restrained looping idle animation affecting only cloth tails, rear mantle and front war-tabard. Arms, hands and weapon remain static to preserve the two-hand grip.
- BP/RP versions synchronized to 1.0.10.

No attack animation, combat AI, finisher logic or magic is included. Those require a separately authored and runtime-reviewed sequence rather than guessed arm pivots.

Static audit passed 25 checks. Blockbench import and Minecraft runtime were not performed.
