# Gravebound — mandatory assistant / contributor instructions

These rules are mandatory. Read this file and `source/docs/ASSISTANT_FAILURE_LOG_AND_PREVENTION.md` before changing models, attachables, manifests, packaging, or approved creature designs.

## 1. Never confuse static validation with runtime success
- Report exactly what was tested: JSON parse, schema/semantic checks, geometry-reference checks, ZIP integrity, Blockbench import, and live Minecraft Bedrock runtime are separate gates.
- Never say an issue is fixed, an add-on works, a model renders, or an attachment is correct unless that exact claim has been verified at the corresponding level.
- A successful ZIP/JSON audit is not an in-game test. Always state when Bedrock runtime testing has not occurred.
- Do not inflate confidence or present theoretical coordinates as observed game behaviour.

## 2. Preserve the approved source and designs
- Start from the latest known-good, approved source package. Do not reconstruct a pack from memory or silently fall back to an older source.
- Keep immutable checkpoints. Build experiments in separate test packs with unique identifiers; never overwrite the user's last known-good package.
- Do not redesign, recolour, simplify, or replace an approved model unless explicitly requested.
- Dread Executioner Champion Concept 30 is approved and frozen. Dread Bastion must follow the user's approved base remodel direction; create the base body first, then separate equipment.
- Dread Bastion is a defensive guardian with a huge maul and Great Bulwark Shield. Do not omit, shrink, or substitute those defining assets.
- Keep the Gravebound/Abyssal Legion visual direction: cold grey-white bone, near-black obsidian armour, dark violet cloth, cold gunmetal and deliberate lineage-specific arcane accents. Do not make grounded Bone Guard elites spectral/ethereal.
- Evolution stages must be genuinely evolved when requested: distinct silhouette, geometry, armour/equipment craftsmanship and identity, not a recolour or recycled base.

## 3. Equipment / attachable engineering
- Treat each weapon and shield as a separate attachable asset unless the user explicitly asks otherwise. Do not bake held weapons into the creature body.
- Before editing an attachable, inspect the full host client entity, geometry, bone hierarchy, item definition, wearable slot, loot/equipment table, attachable definition, render controller, textures, and manifests.
- Verify the complete identifier chain end-to-end: item identifier -> attachable identifier -> geometry identifier -> texture/material/render-controller aliases -> host entity and slot.
- Main-hand and off-hand are distinct. Confirm `slot.weapon.mainhand` / `slot.weapon.offhand`, hand-equipped/allow-off-hand flags where required, equipment loot table, and the correct `rightItem` / `leftItem` host anchor.
- Bone names are case-sensitive. Use actual skeleton names and actual hand bones, not guessed names or forearm sockets.
- Never use raw strings such as `"rightItem"` or `"leftItem"` as Molang `binding`. For model binding use the documented expression `q.item_slot_to_bone_name(context.item_slot)` when that approach is selected.
- If using the copied-host-skeleton method, copy the exact relevant host hierarchy and parent the item mesh bone to the copied item anchor. Microsoft's documented example places the item bone first and appends the copied holder skeleton afterward, so do NOT reject a forward parent reference merely because its parent appears later in the array. Validate that every parent name resolves and that the hierarchy is acyclic. Verify pivots and coordinate spaces; do not assume model-space and parent-local coordinates are interchangeable.
- Do not blindly apply a documented offset (including a -24 Y example) without establishing that it applies to this custom-entity attachment path.
- Check the render controller and aliases exactly against a known-good host. Do not casually change `Geometry.default`, `Material.default`, or `Texture.default` casing; these aliases are used in existing working Gravebound assets.
- Check visible bounds/culling, mesh dimensions in blocks, grip pivot, hand anchor, orientation, ground clearance, and animation transforms. Compare mesh scale to the actual creature, not just cube counts.
- Test main hand and off hand separately. Test a moving/animated arm, not only an idle pose.
- Isolate assignment from rendering: first equip an item directly (e.g. controlled `/replaceitem` test where supported), then test loot-table auto-equipment.

## 3A. Proven working copied-skeleton attachable recipe

**User-confirmed working baseline:** `Gravebound_Skeleton_Parent_Attachment_Test_02` successfully rendered the Standard Bone Guard body and its separate main-hand sword in the user's Minecraft Bedrock game. This is user-reported runtime confirmation, not a test performed by the assistant. Preserve the exact Test 02 package as an immutable golden reference; do not modify it in place.

The proven approach is Microsoft's **copied-host-skeleton / parented item bone** method, not the earlier Molang item-slot binding approach.

### Exact implementation pattern from Test 02
1. Clone the known-good Standard Bone Guard host geometry and client-entity setup. Test 02 body geometry is the Progression 11 Standard Bone Guard geometry with only a unique geometry identifier; its body texture is byte-identical to P11.
2. In the attachable's geometry, include the complete host skeleton (Test 02: 36 copied host bones), retaining exact bone names, parent links, pivots, and rotations. Remove the host body's cubes and any irrelevant host-only binding data from the copied skeleton.
3. Add the equipment mesh as its own bone and set its `parent` to the actual item anchor in the copied skeleton. For the proven main-hand sword, the mesh bone is `standard_sword_parent_test` with `parent: "rightItem"`.
4. **Important ordering:** Test 02 and Microsoft's example put the equipment bone FIRST, before the copied skeleton bones, even though its parent `rightItem` appears later. This forward parent reference is intentional and WORKS in the user's game. Do not reorder it to parent-first.
5. Rebase the weapon mesh to the copied hand-anchor pivot. Test 02's `rightItem` pivot is `[4.75, 9.8, -0.2]`; the weapon bone pivot is exactly the same. Translate every sword cube `origin` and every per-cube `pivot` by that same anchor vector, preserving cube sizes, face UVs, and the original weapon bone rotation `[56, 0, 17]`. This makes the weapon bone's positional offset from its parent anchor zero while preserving the grip-relative mesh transform.
6. The host client entity must have `enable_attachables: true`. Keep its working body render-controller aliases as in P11 (uppercase `Geometry.default`, `Material.default`, `Texture.default`). Keep the equipment render-controller aliases as in P11 (lowercase `geometry.default`, `material.default`, `texture.default`). Do not normalize their casing.
7. Keep the equipment separate: BP item identifier equals attachable identifier and attachable `description.item`; item uses `minecraft:hand_equipped: true` and `minecraft:wearable.slot = "slot.weapon.mainhand"`; host entity equips it through its loot table's main-hand slot. Verify the whole identifier chain and all referenced files.
8. BP manifest depends on RP header UUID and exact RP header version; no reverse RP dependency. When updating packs with reused header UUIDs, increment header and module versions and keep the BP dependency version synchronized.
9. Test 02's host test entity has no movement/attack animations. Its success proves static body rendering and static main-hand sword attachment, but not animated arm-following, offhand shields, combat behavior, or every mob/tier. Test 03 is user-confirmed working in Minecraft for static offhand shield rendering and spawn equipment; see `source/docs/SKELETON_PARENT_OFFHAND_SHIELD_TEST_03.md`. Test 03 intentionally equips only the shield; Test 02 separately equips only the sword. Test 04 is USER-CONFIRMED WORKING IN MINECRAFT for both separate sword + shield on one Standard Bone Guard and animated arm-following; see `source/docs/SKELETON_PARENT_DUAL_ATTACHMENT_ANIMATION_TEST_04.md`. This is user-reported runtime confirmation, not an assistant-run Minecraft test. Test 05 is built and statically validated for Advanced; NOT runtime verified. Test 06 is built and statically validated for Elite with the exact P11 Elite body/texture, separate Elite sword + shield, Elite-specific copied 69-bone skeleton in each 70-bone attachable, a shield-side brace animation, and an attachable-level sword flip/catch prototype. Neither Test 05 nor Test 06 is runtime verified. See `source/docs/SKELETON_PARENT_ADVANCED_DUAL_ATTACHMENT_TEST_05.md` and `source/docs/SKELETON_PARENT_ELITE_DUAL_ATTACHMENT_FLIP_TEST_06.md`.

### Non-negotiable validation
- Copy the exact skeleton from the intended host model, not a different tier's assumed skeleton.
- Confirm the named anchor exists in that copied skeleton and is the actual hand anchor.
- Validate parent references resolve and graph is acyclic; do not impose universal parent-before-child ordering.
- Preserve the equipment's grip-relative transforms when rebasing; never translate only the bone pivot while leaving cube origins/pivots behind.
- Keep host geometry/render setup unchanged except unique identifiers and required references.
- Build and audit the final nested MCADDON, not only source folders.
- Record user-reported runtime success distinctly from assistant-performed static validation.

## 4. Pack manifests and packaging
- Behavior Pack must declare its Resource Pack dependency using the Resource Pack header UUID and matching version. Resource Pack must not declare the reverse dependency.
- Validate both manifests, module UUIDs, dependency UUID/version alignment, pack identifiers, and the final outer .mcaddon archive.
- When re-importing an updated pack with the same header UUID, increment its `header.version`; an equal or lower version is ignored by Minecraft. Keep module versions and BP dependency version aligned with the update.
- A client entity belongs in the Resource Pack and its identifier must match the Behavior Pack entity identifier exactly.
- Never infer that activating two packs independently makes a reversed or missing dependency correct.
- Re-open the exact final archive after packaging and validate the bytes that will be delivered, not only the staging directory.
- Never use an unsupported geometry directory or assume a path is valid because the JSON exists. Check Bedrock's expected resource-pack paths and resolve every referenced geometry.

## 5. Required build / test workflow
1. Identify the exact current approved source and record its version/hash.
2. Inspect the entire relevant dependency chain before editing.
3. Make the smallest isolated change; do not batch unrelated pivots, geometry, manifests, and designs into one untraceable patch.
4. Run the repository's source validation and semantic tests. Follow `source/BUILD_INSTRUCTIONS.md`.
5. Build with the repository packager where applicable. Re-open and audit the final .mcaddon archive.
6. Compare the output against the baseline: entity geometry, texture, render controller, attachables, item definitions, loot tables, and manifests.
7. For visual/runtime changes, require an actual Minecraft Bedrock smoke test on the target version and inspect Content Log. If the assistant cannot run Minecraft, explicitly mark runtime as unverified and ask for the user's observed result before claiming success.
8. Deliver a concise change list, validation evidence, known limitations, and one clear test command per code block.

## 6. Collaboration rules
- Execute direct instructions without repeated stalling, filler, or unnecessary questions.
- Do not generate concept images when the user asked for model/package editing. Image generations are limited and must not be wasted.
- If an approved design already exists, use it; do not generate a competing concept.
- Do not claim a file was inspected, built, uploaded, tested, or committed unless the operation actually succeeded.
- When an error is reported, inspect the exact failing artifact and log first. Do not blindly create another numbered progression or patch.
- When a user says the result is wrong, acknowledge it plainly, identify the underlying cause, and fix the cause rather than defending the output.
- Preserve the user's approved assets, naming, palette, and explicit constraints. Do not make the user repeat instructions already recorded here.

## 7. Truthful release status
Use explicit labels:
- **Static validation passed** — only the named static checks passed.
- **Blockbench import verified** — the exact geometry imported successfully.
- **Minecraft runtime verified** — the exact package was tested in-game on the stated Bedrock version and the relevant behaviour was observed.
- **Not runtime verified** — no claim about in-game rendering or behaviour is allowed.

Read the detailed failure log for concrete past regressions and their prevention rules.


## 3B. Test 04 runtime milestone — user-confirmed

**Skeleton Parent Dual Attachment + Animation Test 04 is now USER-CONFIRMED WORKING IN MINECRAFT (2026-12-14).** The user tested the package and reported that it works. Test 04 combines the proven separate main-hand sword and off-hand shield on one Standard Bone Guard and runs the looping arm-sweep animation. This is user-reported runtime confirmation; the assistant did not personally launch Minecraft. Treat this exact Test 04 package as a successful checkpoint. Do not claim an exact Bedrock version, Content Log cleanliness, or detailed clipping assessment because those were not reported. See `source/docs/SKELETON_PARENT_DUAL_ATTACHMENT_ANIMATION_TEST_04.md` for exact package hashes and scope.

This establishes the working path for dual separate equipment with animated arm-following on the Test 04 host. It does NOT automatically prove all Bone Guard tiers, other undead skeletons, Bastion, Executioner, combat animations, or every animation state. For each new host, copy its exact skeleton and validate its own hand anchors and transforms. Keep future tests isolated and preserve Test 02, Test 03, and Test 04 as immutable successful references.


## 3C. Advanced Bone Guard dual attachable test — Test 05

**Skeleton Parent Advanced Dual Attachment + Animation Test 05 is built and statically validated; NOT runtime verified.** It uses the exact Advanced Bone Guard body geometry and texture from Progression 11, preserving 45 host bones and 242 body cubes. Each separate sword/shield attachable contains the equipment mesh bone first plus the exact copied 45-bone host skeleton (46 total bones), parented to the real `rightItem` / `leftItem` anchors. The Advanced sword and shield are assigned to both hands on one clone. A looping arm sweep targets the Advanced host's `left_upper_arm` / `right_upper_arm` bones. Four fresh manifest UUIDs isolate the package, with BP → RP dependency only. Exact checks, commands, hashes and limitations: `source/docs/SKELETON_PARENT_ADVANCED_DUAL_ATTACHMENT_TEST_05.md`.

Do not generalize Test 04 runtime success to the Advanced model until the user tests Test 05. Preserve Test 05 as an immutable test artifact. If it succeeds, record the user-reported scope separately. The Elite sword flip/catch is a separate animation prototype; a basic arm-sweep test does not prove it.


## 3D. Elite Bone Guard dual attachable + sword flourish — Test 06

**Test 06 is built and statically validated; NOT runtime verified.** It uses the exact P11 Elite body (69 bones, 325 cubes) and byte-identical Elite atlas. Each separate sword/shield attachable has its own equipment mesh bone first plus the exact copied 69-bone Elite skeleton (70 total bones). The Elite sword is parented to the actual rightItem anchor; Elite shield to leftItem. The shield source mesh has a nonzero root pivot, and Test 06 preserves that pivot as an offset from the host hand anchor rather than discarding it. The Elite left arm performs a defensive brace. The sword attachable defines its own animation mapping and scripts/animate entry for a full-turn lift-and-return flip/catch prototype. Microsoft's attachable schema supports attachable-level animations and scripts/animate. This prototype's actual Bedrock playback and visual catch remain unverified. Four fresh UUIDs isolate the pack; BP → RP dependency only. Exact hashes, anchors, validation and test commands: `source/docs/SKELETON_PARENT_ELITE_DUAL_ATTACHMENT_FLIP_TEST_06.md`.

Test 05 Advanced and Test 06 Elite were deliberately prepared as separate test packages for the user to import/test together. Keep both immutable. Do not mark either tier runtime-successful until the user reports the exact result. Do not claim the sword toss/catch is proven merely because its animation JSON and attachable animation references pass static checks.
