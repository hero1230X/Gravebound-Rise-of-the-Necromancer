# Skeleton Parent Attachment Test 03 — Offhand Shield

**Status: Static validation passed; not runtime verified.** The assistant has not launched Minecraft. The offhand shield's visibility, alignment, automatic equipment assignment, and Content Log behaviour require the user's in-game test.

## Purpose

Test the copied-host-skeleton attachable method on the Standard Bone Guard's **offhand shield**. Test 02 remains the immutable, user-confirmed mainhand-sword golden reference and was not changed.

## Exact package

- MCADDON: `Gravebound_Skeleton_Parent_Attachment_Test_03/Gravebound_Skeleton_Parent_Attachment_Test_03.mcaddon`
- Source ZIP: `Gravebound_Skeleton_Parent_Attachment_Test_03/Gravebound_Skeleton_Parent_Attachment_Test_03_Source.zip`
- MCADDON SHA-256: `fccf252173f3f7123f1a61a1a3ea62b2435a6a213ae0374796e5137c3adf77e8`
- Source ZIP SHA-256: `2db459c4fd223340acb1e1df950d9534fd8346b62eda22b63ea99547f66d9ee4`
- Test 02 golden MCADDON SHA-256 at build time: `1562c48c81b9dd25f43378b647a74abce391b8b3a44215e7ade3f120daa14b69`
- P11 source MCADDON SHA-256: `ef55cefa00190ed06f067673dc070c33d872984be572746ea257cc934d8dec4d`
- P11 Standard shield geometry SHA-256: `81f4b92f9b6cd16f6c90bb980fc012f18ee756b0634631528143c8ff2f779fba`

## Identifiers and attachment transform

- Host entity: `gravebound:bone_guard_standard_offhand_parent_test`
- Shield item and attachable: `gravebound:bone_guard_standard_shield_parent_test`
- Host body geometry: `geometry.gravebound.bone_guard_t1_offhand_parent_test`
- Shield geometry: `geometry.gravebound.bone_guard_t1_shield_offhand_parent_test`
- Equipment render controller: `controller.render.gravebound_equipment_offhand_parent_test`
- Actual copied host anchor: `leftItem`, parent `left_hand`, pivot `[-4.95, 10.15, -0.55]`.
- Equipment mesh bone: `standard_shield_offhand_parent_test`, parent `leftItem`, pivot exactly `[-4.95, 10.15, -0.55]`.
- The equipment bone is FIRST in the attachable geometry; copied host skeleton bones follow. The forward parent reference to `leftItem` is intentional and matches the Test 02 pattern.

## Source-preservation and transform rules

- The host body/client setup is cloned from Test 02, with only unique identifiers and texture path/render-controller references changed. The body geometry was programmatically compared to Test 02 and is otherwise identical. The body texture is byte-identical to Test 02 (256×256).
- The shield mesh is taken from P11 `Resource_Pack/models/entity/equipment/bone_guard/standard_shield.geo.json`, preserving its 22 cubes, cube sizes, face UVs, and cube rotations.
- Rebase each shield cube by **adding** the exact `leftItem` pivot to every cube `origin` and every per-cube `pivot`. Set the mesh-bone pivot to that same anchor. Do not translate only the bone pivot. This uses the same anchor-relative transform that Test 02 used for the right-hand sword.
- Original cube AABB dimensions: 8.125 × 14.875 × 5.375 model units (approximately 0.508 × 0.930 × 0.336 blocks; rotations are preserved, not baked).
- Copied skeleton: 36 bones; total attachable geometry: 37 bones including the shield mesh bone. Parent references resolve and the hierarchy is acyclic.

## Offhand item and equipment chain

The item declares both `minecraft:allow_off_hand: true` and `minecraft:wearable: { "slot": "slot.weapon.offhand" }`, following the existing P11 shield configuration and Microsoft's component documentation:

- https://learn.microsoft.com/en-us/minecraft/creator/reference/content/itemreference/examples/itemcomponents/minecraft_allow_off_hand?view=minecraft-bedrock-stable
- https://learn.microsoft.com/en-us/minecraft/creator/reference/content/itemreference/examples/itemcomponents/minecraft_wearable?view=minecraft-bedrock-stable

The test entity's equipment loot table assigns only the shield and declares zero offhand drop chance. Its Behavior Pack depends on the Resource Pack's exact UUID/version; there is no reverse Resource Pack dependency. Test 03 uses fresh pack/module UUIDs, so it can coexist with Test 02.

## User test

Summon:

```mcfunction
/summon gravebound:bone_guard_standard_offhand_parent_test ~ ~ ~
```

If the body appears but the shield is absent, test the attachable separately from automatic equipment assignment:

```mcfunction
/replaceitem entity @e[type=gravebound:bone_guard_standard_offhand_parent_test,c=1] slot.weapon.offhand 0 gravebound:bone_guard_standard_shield_parent_test 1
```

Report separately whether the body renders, automatic shield assignment works, direct offhand assignment renders, alignment is correct, and the Content Log has errors. Test 03 has no movement/attack animations, so it does not establish animation-following.

## Static checks performed

- Parsed all JSON files.
- Verified entity/item/attachable/geometry/texture/render-controller/loot-table references.
- Verified exact `leftItem` anchor and copied skeleton transforms against the host model.
- Verified all copied bone parents resolve and the hierarchy is acyclic.
- Verified all 22 shield cube origins and cube pivots were translated by the exact leftItem anchor; sizes, UV data, and rotations were preserved.
- Verified body geometry is Test 02's body geometry apart from its unique geometry identifier; texture bytes match Test 02.
- Verified item offhand flags, equipment-table assignment, render-controller alias casing, BP→RP manifest dependency, unique UUIDs, and version alignment.
- Reopened the outer MCADDON and both nested MCPACK archives; ZIP CRC and contained JSON checks passed.

**Do not call this Minecraft-runtime verified until the user reports the in-game result.**
