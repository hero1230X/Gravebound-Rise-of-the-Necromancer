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
9. Test 02's host test entity has no movement/attack animations. Its success proves static body rendering and static main-hand sword attachment, but not animated arm-following, offhand shields, combat behavior, or every mob/tier. Test 03 is user-confirmed working in Minecraft for static offhand shield rendering and spawn equipment; see `source/docs/SKELETON_PARENT_OFFHAND_SHIELD_TEST_03.md`. Test 03 intentionally equips only the shield; Test 02 separately equips only the sword. Test 04 is USER-CONFIRMED WORKING IN MINECRAFT for both separate sword + shield on one Standard Bone Guard and animated arm-following; see `source/docs/SKELETON_PARENT_DUAL_ATTACHMENT_ANIMATION_TEST_04.md`. This is user-reported runtime confirmation, not an assistant-run Minecraft test. Tests 05 (Advanced) and 06 (Elite) were user-confirmed working in the prior combined add-on on 2026-12-14; the user explicitly confirmed the Elite sword flourish worked. This is user-reported Minecraft runtime success, not an assistant-run test. The exact Bedrock version, Content Log status, and detailed clipping/alignment observations were not supplied. Test 07 remodels the Elite body/atlas while retaining its working attachment and flourish implementation; Test 07 is built and statically validated but NOT runtime verified. See `source/docs/SKELETON_PARENT_ADVANCED_DUAL_ATTACHMENT_TEST_05.md` and `source/docs/SKELETON_PARENT_ELITE_DUAL_ATTACHMENT_FLIP_TEST_06.md`.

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

[The remainder of this file is preserved verbatim below; the new mandatory source-archive policy is in section 10.]


## 10. Mandatory GitHub source archive and delivery policy
- GitHub is the persistent source of truth for Gravebound. Commit every source file, model, texture, script, build input, document, validation report, and release created or materially updated for the user to this repository as part of the same work. Do not rely on chat uploads or transient attachments as the only copy.
- Fetch current contents and blob SHA before every edit to an existing repository file. Preserve all unrelated content and use the current SHA; never overwrite from stale content.
- Preserve immutable approved and runtime-tested checkpoints. Use versioned source/release paths; never overwrite golden references.
- Every Gravebound build delivery must include a complete editable source ZIP, installable `.mcaddon`, separate BP/RP `.mcpack` files when applicable, README with changes/install steps/limitations, and SHA-256 checksums for every delivered package. The source ZIP is mandatory every time.
- The source ZIP must include editable source assets and exact scripts/configuration/docs required to reproduce and validate the build. Commit the source tree and build/validation tooling to GitHub too, so future work can retrieve them without another user upload.
- After committing, verify repository paths/commit and verify every local downloadable artifact exists and matches its checksum before sharing links. Never claim upload success without a successful tool result.
- For binary/large files, use Git-data/blob or Git LFS where available. If unavailable, clearly report the limitation and provide a verified download while preserving source and build inputs in GitHub.
- Archive user-provided source inputs in GitHub as immutable checkpoints when technically possible, retaining original filename and checksum. Do not ask for a re-upload when the file already exists in GitHub or accessible conversation/library files.
- Work autonomously where possible: retrieve prior source from GitHub first, build from repository copies, commit changes/reports, then deliver verified downloads. Ask for files only when genuinely absent from GitHub and accessible files.
