# Skeleton Parent Dual Attachment + Animation Test 04

**Status: Static validation passed; NOT runtime verified.** This package has not been launched by the assistant. User-side Bedrock testing is required for dual equipment and, most importantly, animated arm-following.

## Purpose

Combine both separately proven attachment paths on one Standard Bone Guard entity:
- Mainhand sword attached to copied `rightItem`.
- Offhand shield attached to copied `leftItem`.
- A looping client-side animation sweeps both upper arms in opposite directions, testing whether both copied attachable skeletons inherit the host's animated hand transforms.

Test 02 and Test 03 remain immutable, user-confirmed single-equipment baselines. Neither was modified.

## Exact package

- MCADDON: `Gravebound_Skeleton_Parent_Attachment_Test_04/Gravebound_Skeleton_Parent_Attachment_Test_04.mcaddon`
- Source ZIP: `Gravebound_Skeleton_Parent_Attachment_Test_04/Gravebound_Skeleton_Parent_Attachment_Test_04_Source.zip`
- MCADDON SHA-256: `986c856a21e13c9635354bcaf498b2e757d411cdfccb65f9ec63b4f669004b18`
- Source ZIP SHA-256: `81220d053cf37547a39d930f0ca287867dd42ba1337a9d9a538781cf68e8c6a1`
- Test 02 golden MCADDON SHA-256 at build time: `1562c48c81b9dd25f43378b647a74abce391b8b3a44215e7ade3f120daa14b69`
- Test 03 user-confirmed offhand MCADDON SHA-256 at build time: `fccf252173f3f7123f1a61a1a3ea62b2435a6a213ae0374796e5137c3adf77e8`

## Identifiers

- Host entity: `gravebound:bone_guard_standard_dual_parent_test`
- Sword item/attachable: `gravebound:bone_guard_standard_sword_dual_parent_test`
- Shield item/attachable: `gravebound:bone_guard_standard_shield_dual_parent_test`
- Host geometry: `geometry.gravebound.bone_guard_t1_dual_parent_test`
- Sword geometry: `geometry.gravebound.bone_guard_t1_sword_dual_parent_test`
- Shield geometry: `geometry.gravebound.bone_guard_t1_shield_dual_parent_test`
- Sword mesh bone: `standard_sword_parent_test` -> `rightItem`, anchor pivot `[4.75, 9.8, -0.2]`.
- Shield mesh bone: `standard_shield_offhand_parent_test` -> `leftItem`, anchor pivot `[-4.95, 10.15, -0.55]`.

## Source preservation

- Host body geometry is Test 02's Standard Bone Guard body geometry; only the geometry identifier changes.
- Sword attachable geometry is copied from Test 02; only the geometry identifier changes.
- Shield attachable geometry is copied from Test 03; only the geometry identifier changes.
- Both equipment geometries retain the item-first bone and 36 copied host skeleton bones. Every parent resolves and both hierarchies are acyclic.
- The body texture is byte-identical to both proven baselines.
- Four new manifest UUIDs isolate Test 04. BP depends on RP's exact UUID/version; RP has no reverse dependency.

## Dual equipment

The Behavior Pack contains separate item definitions and separate loot-table pools:
- Sword: `minecraft:hand_equipped: true`; wearable `slot.weapon.mainhand`.
- Shield: `minecraft:allow_off_hand: true`; wearable `slot.weapon.offhand`.
- The host equipment component declares zero drop chance for both slots.

## Animation

- Animation identifier: `animation.gravebound.bone_guard_test04.arm_sweep`.
- Length: 2 seconds; looping.
- Targets: `left_upper_arm` and `right_upper_arm`.
- The two upper arms receive mirrored Z rotations between 0 and +/-32 degrees.
- The host client entity references the animation in `description.animations` and starts it using `description.scripts.animate`.
- This is a controlled continuous movement test, not a production combat animation.

## User test

Summon:

```mcfunction
/summon gravebound:bone_guard_standard_dual_parent_test ~ ~ ~
```

Expected: the body, sword and shield all appear; the arms move continuously; both pieces of equipment remain attached and move with their respective hands.

To isolate assignment from rendering, directly assign the missing slot:

```mcfunction
/replaceitem entity @e[type=gravebound:bone_guard_standard_dual_parent_test,c=1] slot.weapon.mainhand 0 gravebound:bone_guard_standard_sword_dual_parent_test 1
```

```mcfunction
/replaceitem entity @e[type=gravebound:bone_guard_standard_dual_parent_test,c=1] slot.weapon.offhand 0 gravebound:bone_guard_standard_shield_dual_parent_test 1
```

Report body visibility, sword visibility, shield visibility, whether both objects move with the arms, any clipping/misalignment, and Content Log errors.

## Static validation performed

- Parsed all 14 JSON files.
- Verified host body geometry, 36 bones.
- Verified sword geometry, 37 bones / 22 mesh cubes; copied from Test 02.
- Verified shield geometry, 37 bones / 22 mesh cubes; copied from Test 03.
- Verified all copied skeleton bone names, parents, pivots, rotations and locators; all parent references resolve; no hierarchy cycles.
- Verified both item/attachable/geometry/controller/texture ID chains.
- Verified both item wearable slots and offhand permission.
- Verified two loot-table pools assign both items to the same host entity; both slot drop chances are zero.
- Verified animation name, looping flag, length, bone targets and keyframes; verified client-entity animation registration.
- Verified BP -> RP dependency UUID/version, no reverse dependency, and four unique manifest UUIDs.
- Reopened the outer MCADDON and both nested MCPACKs; archive CRC and contained JSON parse checks passed.
- Test 02 and Test 03 archives were not modified.

## Not established by static checks

- Whether Bedrock loads and plays the client animation exactly as authored.
- Whether both attachable skeleton copies inherit the host animation transforms.
- Whether both pieces equip together and remain aligned without clipping/culling.
- Content Log cleanliness and target-version runtime behaviour.

**Do not mark Test 04 runtime-verified until the user reports the actual in-game result.**


## User-confirmed runtime result — 2026-12-14

**Status: USER-CONFIRMED MINECRAFT RUNTIME SUCCESS.** After importing and testing this exact Test 04 package, the user reported: "It fucking works". This confirms the combined sword + shield loadout and the animated-arm attachment test succeeded in the user's game. The user described this as a 2/2 milestone with no mistakes (referring to the two consecutive recent tests, Test 03 and Test 04).

Scope of confirmation: Test 04 works in the user's Minecraft runtime with both items present and the arm animation test functioning. The assistant did not personally launch Minecraft. No exact Bedrock version, Content Log capture, or detailed clipping assessment was supplied; do not invent those details. Preserve the Test 04 package as a successful checkpoint.
