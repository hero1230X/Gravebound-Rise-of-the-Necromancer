# Skeleton Parent Elite Dual Attachment + Sword Flip/Catch Test 06

**Status: USER-REPORTED MINECRAFT RUNTIME SUCCESS for the prior combined Test 05 + Test 06 addon (2026-12-14).** The assistant did not launch Minecraft. The user explicitly reported that the Elite sword flourish worked in-game. Test 07 is a separate remodel of the Elite body/atlas and remains NOT RUNTIME VERIFIED.

## Purpose

- Preserve the approved P11 Elite body and texture.
- Equip the separate Elite sword in the main hand and Elite shield in the off hand.
- Animate the shield arm into a defensive brace.
- Animate the sword attachable independently: lift, full turn, return to grip. This is a flip-and-catch prototype; runtime testing must establish whether it plays and reads convincingly.

Test 02–05 are preserved as separate checkpoints.

## Exact package

- MCADDON: `Gravebound_Elite_Dual_Attachment_Flourish_Test_06/Gravebound_Elite_Dual_Attachment_Flourish_Test_06.mcaddon`
- Source ZIP: `Gravebound_Elite_Dual_Attachment_Flourish_Test_06/Gravebound_Elite_Dual_Attachment_Flourish_Test_06_Source.zip`
- Combined Test 05 + Test 06 bundle: `Gravebound_Advanced_and_Elite_Dual_Attachment_Tests_05_06.zip`
- MCADDON SHA-256: `ea17798b78f2a087fb41b7a6103a1164623f4601ff93866d457a1c3722b4673c`
- Source ZIP SHA-256: `4605cbd6e4ac269adeaf7089260f53fdde1ea0314b800d10bdd835e618419a19`
- Combined bundle SHA-256: `56677a6b34acf20556dc4e985c8816b239e81216778e81040217346a296b5c3a`

## Identifiers

- Host: `gravebound:bone_guard_elite_dual_flourish_test`
- Sword item/attachable: `gravebound:bone_guard_elite_sword_dual_flourish_test`
- Shield item/attachable: `gravebound:bone_guard_elite_shield_dual_flourish_test`
- Body geometry: `geometry.gravebound.bone_guard_t1_elite_dual_flourish_test`
- Sword geometry: `geometry.gravebound.bone_guard_t1_elite_sword_dual_flourish_test`
- Shield geometry: `geometry.gravebound.bone_guard_t1_elite_shield_dual_flourish_test`
- Sword mesh bone: `elite_sword_flip_mesh_test06` → `rightItem`.
- Shield mesh bone: `elite_shield_mesh_test06` → `leftItem`.
- Host shield-brace animation: `animation.gravebound.elite_test06.shield_brace`.
- Sword attachable animation: `animation.gravebound.elite_test06.sword_flip_catch`.

## Exact Elite host preservation

- Host geometry is P11 `Resource_Pack/models/entity/bone_guard/tier_i_elite.geo.json`; only its geometry identifier changes.
- Original Elite body: 69 bones and 325 cubes.
- Texture copied byte-identically from P11 `textures/entity/bone_guard/tier_i_elite.png`.
- Main-hand anchor `rightItem`, parent `right_hand`, pivot `[5.32, 10.633000000000001, -0.22000000000000003]`.
- Off-hand anchor `leftItem`, parent `left_hand`, pivot `[-5.5440000000000005, 11.01275, -0.6050000000000001]`.

## Copied-skeleton equipment

- Each attachable contains 70 bones: equipment mesh bone first, then all 69 exact Elite host bones with host cubes removed.
- Sword source mesh: 20 cubes. Shield source mesh: 34 cubes.
- Copied skeleton retains exact bone names, parents, pivots, rotations and locator metadata.
- Sword mesh parents to `rightItem`; shield mesh parents to `leftItem`.
- All mesh cube origins and per-cube pivots are translated by the corresponding exact hand anchor. Cube dimensions, UVs and rotations are preserved.
- **Elite shield pivot exception handled:** its original mesh root pivot is nonzero, `[-0.728, 0.868, 1.012]`. The new mesh pivot is anchor + this original source pivot, preserving the source pivot-to-cube transform instead of flattening the pivot to the anchor. This differs intentionally from the zero-pivot sword and from zero-pivot Standard/Advanced shields.
- Sword is mainhand with `minecraft:hand_equipped: true` and `slot.weapon.mainhand`. Shield uses `minecraft:allow_off_hand: true` and `slot.weapon.offhand`.
- Two loot-table pools equip both items; the source Elite host's zero-drop slot configuration is preserved.
- Four fresh manifest UUIDs isolate Test 06. BP depends on RP by exact UUID/version; RP has no reverse dependency.
- Host and equipment render-controller alias casing cloned from successful Test 04.

## Animation prototype

- Host animation braces the left upper arm/forearm so the shield has a separate defensive movement.
- Right arm remains mostly still so the sword flourish can be evaluated independently.
- Sword attachable declares its own `animations` mapping and `scripts.animate` entry. The animation rotates the sword mesh bone through a full turn, lifts it away from the hand, then returns it to the grip and holds.
- Microsoft Bedrock's attachable definition supports attachable-level animation mappings and `scripts.animate`; see [Attachables Documentation](https://learn.microsoft.com/en-us/minecraft/creator/reference/content/attachablereference/examples/attachabledefinitions/attachable?view=minecraft-bedrock-stable) and [Using Attachables](https://learn.microsoft.com/en-us/minecraft/creator/documents/attachables?view=minecraft-bedrock-stable).
- **Runtime result:** the user subsequently tested the combined Test 05 + Test 06 add-on and confirmed that it worked, explicitly including the Elite flourish. This supersedes the earlier runtime-pending status for this exact Test 06 package. The assistant did not launch Minecraft. The user did not provide exact Bedrock version, Content Log output, or detailed clipping measurements.

## User test

Summon:

```mcfunction
/summon gravebound:bone_guard_elite_dual_flourish_test ~ ~ ~
```

If needed, isolate assignment:

```mcfunction
/replaceitem entity @e[type=gravebound:bone_guard_elite_dual_flourish_test,c=1] slot.weapon.mainhand 0 gravebound:bone_guard_elite_sword_dual_flourish_test 1
```

```mcfunction
/replaceitem entity @e[type=gravebound:bone_guard_elite_dual_flourish_test,c=1] slot.weapon.offhand 0 gravebound:bone_guard_elite_shield_dual_flourish_test 1
```

Report body visibility, both equipment items, shield brace, sword spin/lift/return, whether the catch visually lands in the hand, clipping, and Content Log errors.

## Static validation performed

- Parsed all 15 JSON files.
- Verified exact P11 Elite body bones/cubes and byte-identical texture.
- Verified both attachables contain 70 bones and their exact copied 69-bone host skeletons.
- Verified 20 sword mesh cubes and 34 shield mesh cubes.
- Verified all parent references resolve and both skeleton graphs are acyclic.
- Verified every cube origin/pivot transform, cube dimensions, UV face data and rotations.
- Verified Elite shield nonzero source root pivot is preserved relative to the left hand anchor.
- Verified item identifiers, attachable identifiers, geometry IDs, textures, render controllers, wearable slots, offhand permission, loot pools, animation mappings, scripts and host animation registration.
- Verified four unique manifest UUIDs and BP → RP dependency direction/version.
- Reopened the final MCADDON and both nested MCPACKs; CRC passed and packaged JSON parsed.
- Reopened source ZIP and combined Test 05 + Test 06 bundle; CRC passed.

## User runtime result (2026-12-14)

The user confirmed the prior combined Test 05 + Test 06 add-on worked in Minecraft and specifically said that the Elite flourish worked. This is user-reported runtime confirmation for the previous P11 Elite body/texture and Test 06 equipment/animation implementation; the assistant did not personally launch Minecraft.

The exact Bedrock version, Content Log cleanliness, and detailed hand/clipping observations were not supplied. Test 07 changes the Elite body geometry and texture atlas, so the remodelled package requires its own in-game check even though the original flourish/attachment implementation was confirmed working.
