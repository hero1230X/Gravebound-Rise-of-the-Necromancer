# Skeleton Parent Advanced Dual Attachment + Animation Test 05

**Status: USER-REPORTED MINECRAFT RUNTIME SUCCESS for the prior combined Test 05 + Test 06 addon (2026-12-14).** The assistant did not launch Minecraft. The user reported that both Advanced and Elite worked in-game, including the Elite sword flourish. The separately remodelled Elite package in Test 07 is a new build and remains NOT RUNTIME VERIFIED.

## Purpose

Use the Advanced Bone Guard from Bone Guard Full Progression 11, retain its approved body and Advanced texture, equip its separate Advanced sword in the main hand and Advanced shield in the off hand, and animate both upper arms to test whether the two attachables inherit the Advanced host's animated hand transforms.

Test 02, Test 03, and Test 04 are immutable successful references and were not modified.

## Exact package

- MCADDON: `Gravebound_Advanced_Dual_Attachment_Test_05/Gravebound_Advanced_Dual_Attachment_Test_05.mcaddon`
- Source ZIP: `Gravebound_Advanced_Dual_Attachment_Test_05/Gravebound_Advanced_Dual_Attachment_Test_05_Source.zip`
- MCADDON SHA-256: `4bbfe8354776886aa954e37553980f31725b8bfd2c7d5c5a0f73f627a149a81d`
- Source ZIP SHA-256: `5ab3d4616ff27586ef5a019aaddfde87752f9a6e850a14051289d11c9873f82e`
- BP MCPACK SHA-256: `8334ca667ea356c93a5b9f42b45a80e239a1d8417ee41821e83255ca9c30b1de`
- RP MCPACK SHA-256: `09617ade8faa6118988d242bbc3f13295d1a8d4b2513088ae673112ce55dc664`

## Identifiers

- Host entity: `gravebound:bone_guard_advanced_dual_parent_test`
- Mainhand sword item/attachable: `gravebound:bone_guard_advanced_sword_dual_parent_test`
- Offhand shield item/attachable: `gravebound:bone_guard_advanced_shield_dual_parent_test`
- Host geometry: `geometry.gravebound.bone_guard_t1_advanced_dual_parent_test`
- Sword geometry: `geometry.gravebound.bone_guard_t1_advanced_sword_dual_parent_test`
- Shield geometry: `geometry.gravebound.bone_guard_t1_advanced_shield_dual_parent_test`
- Sword mesh bone: `advanced_sword_dual_parent_test` → `rightItem`.
- Shield mesh bone: `advanced_shield_dual_parent_test` → `leftItem`.
- Animation: `animation.gravebound.bone_guard_advanced_test05.arm_sweep`.

## Exact Advanced source preservation

- Host geometry is P11 `Resource_Pack/models/entity/bone_guard/tier_i_advanced.geo.json`; the only body-geometry change is the unique test geometry identifier.
- Original Advanced body geometry: 45 bones and 242 cubes.
- The host texture is copied byte-identically from P11 `textures/entity/bone_guard/tier_i_advanced.png`.
- Main-hand anchor: `rightItem`, parent `right_hand`, pivot `[4.75, 9.8, -0.2]`.
- Off-hand anchor: `leftItem`, parent `left_hand`, pivot `[-4.95, 10.15, -0.55]`.
- Animation targets the actual Advanced bones `left_upper_arm` and `right_upper_arm`.

## Copied-skeleton attachments

- Each attachable contains 46 bones: its equipment mesh bone FIRST, followed by the exact 45-bone Advanced host skeleton with host cubes removed.
- Every copied bone retains its exact source name, parent, pivot, rotation and locator metadata.
- The item mesh bone is parented to the correct copied hand anchor. The forward parent references are intentional and follow the user-confirmed Test 02–04 pattern.
- Advanced sword source mesh: 22 cubes; original sword root rotation `[56, 0, 17]` retained.
- Advanced shield source mesh: 22 cubes.
- Each mesh bone pivot equals its actual hand-anchor pivot. Every mesh cube origin and every per-cube pivot is rebased by that exact anchor vector. Cube dimensions, face UV data, rotations and other mesh fields are preserved.
- The Behavior Pack contains two loot-table pools assigning both items to the same host. Mainhand drop chance and offhand drop chance are both zero.
- Sword retains `minecraft:hand_equipped: true` and wearable slot `slot.weapon.mainhand`. Shield retains `minecraft:allow_off_hand: true` and wearable slot `slot.weapon.offhand`.
- Host render-controller alias casing is cloned from Test 04: uppercase `Geometry.default`, `Material.default`, `Texture.default`; equipment aliases remain lowercase `geometry.default`, `material.default`, `texture.default`.
- Four fresh manifest UUIDs isolate Test 05. BP depends on the RP header UUID and exact version; RP has no reverse dependency.

## User test

Summon:

```mcfunction
/summon gravebound:bone_guard_advanced_dual_parent_test ~ ~ ~
```

If either item is missing, test direct equipment assignment separately:

```mcfunction
/replaceitem entity @e[type=gravebound:bone_guard_advanced_dual_parent_test,c=1] slot.weapon.mainhand 0 gravebound:bone_guard_advanced_sword_dual_parent_test 1
```

```mcfunction
/replaceitem entity @e[type=gravebound:bone_guard_advanced_dual_parent_test,c=1] slot.weapon.offhand 0 gravebound:bone_guard_advanced_shield_dual_parent_test 1
```

Report body visibility, sword visibility, shield visibility, whether both items follow their animated arms, any hand misalignment/clipping, and Content Log errors.

## Static validation performed

- Parsed all 14 JSON files.
- Compared the entire Advanced host geometry to the P11 source; only the geometry identifier differs.
- Verified 45 host bones and 242 body cubes.
- Verified both attachable geometries contain 46 bones, 22 equipment cubes each, exact copied skeleton metadata, resolved parent references and acyclic hierarchies.
- Verified every cube origin and per-cube pivot against the exact hand-anchor translation; preserved dimensions, UV face data and rotations.
- Verified item identifiers, wearable slots, offhand permission, attachable IDs, geometry IDs, loot-table assignments and zero-drop configuration.
- Verified host entity/client entity identifier, texture, geometry, render controller, `enable_attachables`, animation registration and arm targets.
- Verified four unique manifest UUIDs and exact BP → RP dependency; no reverse dependency.
- Reopened the outer MCADDON and both nested MCPACKs; CRC checks passed and packaged JSON parsed.
- Reopened source ZIP; CRC passed.

## User runtime result (2026-12-14)

The user imported and tested the combined add-on containing Advanced Test 05 and Elite Test 06, then reported that both worked in Minecraft. The user's report also explicitly confirmed that the Elite sword flourish worked. This establishes user-reported runtime success for the prior combined package, including the Advanced test. The assistant did not personally launch Minecraft.

The user did not provide the exact Bedrock version, Content Log output, or a detailed clipping/hand-alignment assessment. Test 07 keeps the Advanced Test 05 assets unchanged, but the updated combined package has not yet been runtime-tested.
