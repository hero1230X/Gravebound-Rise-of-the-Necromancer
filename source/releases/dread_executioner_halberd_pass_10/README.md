# Dread Executioner Halberd — Pass 10

Pass10 corrects the Bedrock attachable architecture and Blood Omen locator coordinate treatment. It preserves the approved 66-cube weapon design and frozen Executioner body.

## Changes
- Uses a single weapon root bound with q.item_slot_to_bone_name(context.item_slot) (Bedrock geometry format 1.16.0).
- Removes the 32 empty copied host-skeleton bones from the binding-based attachable geometry.
- Restores all eight Blood Omen locators to their original bone-local offsets; Pass09 incorrectly subtracted the entity anchor from these offsets.
- Retains all 66 cube origins, dimensions, UVs, per-cube pivots/rotations, root rotation, weapon texture, identifiers and frozen body assets.
- BP/RP/dependency version: 1.0.19.

## Validation
- 58 production JSON files parse.
- Left-hand anchor transforms to weapon-local [-0.00000037,-7.35730929,0], placing it on the shaft centreline (lateral error below 0.000001 model units).
- All eight locators transform to the blade region.
- Oriented-box separating-axis test: zero intersections with head, jaw or antlers in the intended static pose.
- ZIP CRC, pack/dependency consistency and all SHA-256 checks pass.

## Verification boundary
This is a structurally and mathematically checked candidate, not runtime-approved. Blockbench application import, Minecraft Bedrock runtime, actual engine-side attachment rendering, particle alignment, Content Log and Android performance are NOT TESTED. Do not begin attack/flourish animations until the user approves the weapon.

See STATIC_AUDIT.md and SHA256SUMS.txt.
