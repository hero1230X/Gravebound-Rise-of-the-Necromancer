# Pass 10 Static Audit

## Root cause
Pass09 had a root bone with neither binding nor parent, while retaining 32 empty copied body bones. This was not a valid documented attachable architecture. Pass09 also subtracted the rightItem entity anchor from eight locator offsets that were already local to the weapon bone.

## Attachment
- Item: gravebound:dread_executioner_halberd, slot slot.weapon.mainhand.
- Attachable identifier: gravebound:dread_executioner_halberd.
- Geometry: geometry.gravebound.dread_executioner_halberd, format 1.16.0.
- Sole root binding: q.item_slot_to_bone_name(context.item_slot).
- Host rightItem: child of dread_right_hand, pivot [1.85,19.2,-3.72].
- No copied body skeleton in the attachable geometry.

## Preservation
- 66 cubes; all origins, sizes, UVs, cube pivots and rotations match Pass09.
- Root rotation [0,0,-31.09731] retained.
- Weapon texture and identifiers retained.
- Frozen body geometry and base texture unchanged.
- Eight Blood Omen locators restored from Pass08 bone-local offsets.

## Geometry mathematics
- Frozen left hand: [-1.95,12.9,-3.72].
- Inverse root transform gives weapon-local [-0.0000003706,-7.35730929,0]. Shaft-centreline lateral error < 0.000001 model units.
- Restored locators transform to the blade region, with front/rear Z layers preserved.
- Oriented-box separating-axis test: zero intersections between weapon cubes and head, jaw or antler cubes. AABB-only checks are unsuitable for this diagonal model because they over-report intersections.

## Static checks
- 58 production JSON files parse; no JSON errors.
- BP/RP header/module versions and BP dependency synchronized at 1.0.19.
- 66-cube preservation and 8-locator checks pass.
- MCADDON contains standalone BP/RP packs byte-identically.
- ZIP CRC tests and SHA-256 verification pass.

## Not tested
Blockbench GUI import, Minecraft Bedrock runtime, actual engine-side binding behavior, live face clearance, particle rendering, Content Log and Android performance. Static mathematics does not certify runtime behavior.
