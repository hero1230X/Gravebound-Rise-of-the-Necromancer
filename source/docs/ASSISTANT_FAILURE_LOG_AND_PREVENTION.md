# Gravebound assistant failure log and prevention record

This document records recurring assistant mistakes from the Gravebound model/equipment development sessions. It is intentionally blunt. Future assistants must use it as a regression checklist, not as optional background.

## A. False confidence and misleading verification

1. **Claimed complete audits that were not complete.** Earlier Progression 05/06 audits reported zero errors or implied all attachments were correct, but later runtime reports showed geometry-not-found errors, invisible equipment, underground weapons, and incorrect pivots.
   - Prevention: audit the exact final archive, not stale extracted files or a previous version. Record the exact pack versions and SHA-256. Static checks must never be described as proof of runtime rendering.

2. **Stale audit metadata.** At least one audit summary was version 1.0.2 while the actual pack manifests had advanced to 1.0.4. This made the claimed audit status unreliable.
   - Prevention: audit metadata must be generated from the exact archive being delivered. Assert BP/RP manifest versions and dependency versions match the audit record.

3. **False alarms from incomplete inspection.** The assistant claimed some geometries lacked item-slot bindings, then retracted the claim after inspecting the complete files. Other audits missed genuine pivot, hierarchy, and geometry-path faults.
   - Prevention: inspect complete files and references before declaring a defect. Distinguish confirmed defect, suspected defect, and ruled-out hypothesis.

4. **Repeatedly saying fixes were complete without live Bedrock evidence.** Progression packages were called fixed even though no live Minecraft test had been performed.
   - Prevention: use the explicit status labels in root `AGENTS.md`. Never claim an item is held correctly until observed in-game.

## B. Geometry paths, attachment bones, and equipment

5. **Unsupported geometry directory caused missing geometry.** Earlier Bone Guard equipment geometries were placed under an unsupported `models/equipment/` path, leading to errors such as `geometry not found`.
   - Prevention: use the known-good Bedrock resource-pack geometry path and resolve every attachable geometry identifier against the actual geometry files inside the final RP.

6. **Invalid Molang binding syntax.** Progression 09 used literal strings such as `"rightItem"` / `"leftItem"` as `binding`, producing unknown-token errors for `rightitem` and `leftitem`.
   - Prevention: never use a bone name as a raw Molang binding expression. Use the documented `q.item_slot_to_bone_name(context.item_slot)` expression for model binding, or implement the copied-skeleton approach correctly.

7. **Hand anchors were sometimes attached to forearms or misplaced.** Earlier audits found sockets on forearms rather than hands, plus incorrect Advanced sword and Elite shield pivots.
   - Prevention: inspect the complete hierarchy and attach at the actual hand/grip point. Verify right and left sides independently and animate the arm during the test.

8. **Parent hierarchy references were not audited consistently, and a later audit produced a false ordering rule.** The assistant treated forward parent references as inherently invalid. Microsoft's documented copied-skeleton attachable example deliberately places the weapon bone first with `parent: "rightItem"`, then appends the copied host skeleton containing `rightItem`.
   - Prevention: verify that every parent name resolves and that the hierarchy is acyclic. Do not enforce parent-before-child array ordering as a universal Bedrock rule. For copied-skeleton attachables, follow the exact documented item-first / copied-skeleton-after pattern unless a target-version schema or runtime test proves otherwise.

9. **Pivots were treated as if visual alignment could be solved by arbitrary offsets.** Advanced/Elite pivots, Bastion maul grip, Executioner halberd pivot and hand socket positions were missed or corrected inconsistently across revisions.
   - Prevention: derive pivots from the actual mesh grip, actual host hand pivot, and documented coordinate system. Keep a per-entity attachment drawing/table. Never stack offsets without a clear transform calculation and test.

10. **Equipment mesh dimensions were not compared to creature scale.** P10 Bone Guard swords were only about 0.5–0.7 blocks long and shields about 0.36–0.59 blocks high, far too small relative to the models. This was missed by earlier audits.
    - Prevention: calculate mesh bounding dimensions in Bedrock blocks and compare against the creature's measured height and intended weapon proportions. Cube count is not a scale check.

11. **Dread Bastion shield was positioned too low.** P10 calculations put the bottom about 0.35 blocks below ground. P11 moved the left-hand anchor and scaled/rebased the shield, but calculated clearance was only about 0.027 blocks — too tight to call safe.
    - Prevention: allow a sensible ground-clearance margin and confirm in-game from multiple views. Do not treat a near-zero theoretical clearance as a pass.

12. **Dread Bastion maul and Executioner halberd pivots/bounds were mishandled.** Earlier work placed the maul below its grip and had erroneous Executioner visible bounds; later revisions rebased the halberd grip and recalculated bounds.
    - Prevention: set pivots at real grip positions, calculate bounds from the actual mesh, and verify culling while moving.

13. **Off-hand configuration was incomplete or not consistently verified.** Earlier audits missed explicit shield offhand declarations/allow-off-hand details.
    - Prevention: validate item wearable slot, `minecraft:allow_off_hand`, hand-equipped flags where applicable, loot-table assignment, and leftItem anchor as one chain.

14. **Item assignment and attachable rendering were conflated.** Some tests relied on equipment loot tables, making it unclear whether the item failed to equip or equipped but failed to render.
    - Prevention: direct-equip test first, then loot-table test. Capture Content Log and distinguish missing item, missing attachable, missing geometry, and wrong transform.

15. **The first skeleton-parented experiment made the entire creature invisible.** Test 01 reversed the pack dependency: the Resource Pack depended on the Behavior Pack, while the Behavior Pack had no Resource Pack dependency. Test 02 corrected the direction so BP depends on RP. Test 01 was not a valid visual attachment test because the host model itself did not render.
   - Prevention: always verify BP manifest dependencies point to the RP header UUID and matching version. Add a baseline render check for the host entity before testing equipment. **Test 02 is now user-confirmed working in Minecraft:** the Standard Bone Guard body and separate main-hand sword rendered successfully. Preserve Test 02 as the golden reference.

16. **A false-positive hierarchy-order defect was reported against Skeleton Parent Attachment Test 02.** The assistant said the weapon bone preceding the copied `rightItem` bone violated a required parent-before-child rule. Microsoft's official `Using Attachables` documentation explicitly demonstrates the opposite order: the item bone is first, points to `rightItem`, and the holder's skeleton is pasted after it (steps 2–6 and sample geometry). Test 02's item-first ordering is intentional and follows the documented pattern; it must not be reordered based solely on array position.
   - Prevention: validate that the referenced parent exists somewhere in the same geometry and that the parent graph has no cycles. Do not call this documented forward reference an error. Source: https://learn.microsoft.com/en-us/minecraft/creator/documents/attachables?view=minecraft-bedrock-stable

17. **The copied-skeleton method was started without a minimal host-render acceptance gate.** The test was created as a new pack, but the assistant did not first prove that a copy of the host client entity, render controller, texture, and geometry rendered unchanged.
    - Prevention: build a no-equipment clone first and confirm it renders. Only then add a single attached weapon. Preserve the known-good client entity and render controller exactly except identifiers needed for the clone.

18. **Render-controller aliases and client entity setup were not compared systematically.** The test created new client entity and render-controller files instead of first cloning a known-good setup and changing only identifiers/references.
    - Prevention: clone the exact known-good RP client entity and render-controller structure, then make the smallest necessary edits. Do not introduce unnecessary renderer changes during an attachment experiment.

## C. Design and collaboration failures

19. **Elite Bone Guard first concept did not meet evolution requirements.** It was too thin, reused the prior model/equipment/texture, and looked like a recolour rather than a genuine Elite evolution. The user explicitly required a taller/broader, fully armoured, distinct silhouette and equipment.
    - Prevention: higher ranks must visibly evolve in geometry, proportions, armour coverage, equipment craftsmanship/scale and identity. Preserve the grounded Bone Guard aesthetic; do not make it spectral.

20. **Approved designs were not consistently treated as frozen.** The assistant drifted from approved Dread Bastion/Executioner direction, forgot the Bastion's huge hammer and shield, and at times proposed extraction or concept changes when the user asked for the base remodel first.
    - Prevention: record approved design constraints and execute in the requested order. For Bastion: base remodel first, equipment separate afterward. For Executioner: preserve the approved Champion Concept 30 body; halberd remains separate. Never substitute a new concept for an approved model.

21. **The separate-equipment architecture was suggested too late.** The user had to propose that weapons should be separate attachable assets after many attempts to make weapons appear embedded/held correctly.
    - Prevention: identify native Bedrock attachables as the intended architecture early for mobs that need independently held weapons and shields. Do not waste iterations on baked-in held geometry.

22. **Image-generation attempts were wasted.** The assistant generated or proposed unnecessary concept images after the user had already approved the first design and explicitly asked for remodeling rather than new concepts.
    - Prevention: do not call image generation for a model/package editing task unless the user explicitly requests a new or edited image. Once a design is approved, use the approved reference; no alternative concepts.

23. **The assistant stalled and repeatedly asked/planned instead of executing.** The user repeatedly asked for direct action, batching related work, and fewer redundant questions.
    - Prevention: execute the next concrete task, batch compatible checks, ask only for genuinely missing essential information, and avoid progress narration that does not deliver work.

24. **The assistant made confident claims about fixes without explaining what was and was not verified.**
    - Prevention: each delivery must state exact changes, exact checks, exact untested areas, and any remaining risks. Never hide behind a generic "validated" claim.

## D. Required checklist before any future equipment package

- [ ] Approved base geometry and texture preserved; only intended changes made.
- [ ] BP/RP identifiers, module UUIDs, versions and dependency direction verified.
- [ ] Client entity identifier exactly matches BP entity.
- [ ] Client entity geometry, texture, material, render controller and aliases resolve.
- [ ] `enable_attachables: true` is present on the intended host.
- [ ] Item identifier, attachable identifier, geometry, texture and render controller chain resolves.
- [ ] Correct mainhand/offhand wearable slot and equipment assignment are configured.
- [ ] Actual `rightItem` / `leftItem` anchors are children of the correct hand bones.
- [ ] Every geometry parent reference resolves and the hierarchy is acyclic; do not assume parent bones must appear earlier in the array.
- [ ] Binding method is internally consistent: valid Molang binding OR copied skeleton; never a broken hybrid.
- [ ] Weapon mesh bone is parented to the correct copied anchor in the copied-skeleton method.
- [ ] Grip pivot, mesh bounds, orientation, scale and visible bounds are measured.
- [ ] Weapon and shield dimensions are compared to creature height.
- [ ] Direct-equipment test is separated from loot-table auto-equipment test.
- [ ] Final archive is reopened and validated after packaging.
- [ ] In-game test on the target Bedrock version confirms host visibility, item visibility, hand placement, animation-following, ground clearance, and Content Log cleanliness.
- [ ] Release status clearly distinguishes static validation from runtime verification.

## E. Current state of the attachment experiments

- **Progression 11:** strongest previous complete production package; static checks passed. Its original attachment positioning approach is not the newly proven copied-skeleton implementation. Preserve as a source checkpoint.
- **Skeleton Parent Attachment Test 01:** invalid test; BP/RP dependency direction was reversed, so host model invisibility was expected.
- **Skeleton Parent Attachment Test 02:** **USER-CONFIRMED WORKING IN MINECRAFT.** The user reports that the test finally worked after the corrected package was imported. The package uses BP -> RP dependency, version [1, 0, 1], copied host skeleton (36 bones), item-first weapon bone parented to `rightItem`, anchor-relative pivot/cube transform, and a separate main-hand item/attachable. This is the proven golden reference for the static main-hand path. The assistant did not run the game; runtime confirmation comes from the user's report.
- **Still unproven:** the remodelled Elite body/atlas in Test 07 (static validation only); Dread Bastion equipment; Executioner halberd; and combat/movement behaviours beyond the exact user-confirmed Bone Guard arm-sweep and Elite flourish tests.
- **Skeleton Parent Attachment Test 03:** built as a separate offhand shield experiment. Static validation passed; **USER-CONFIRMED MINECRAFT RUNTIME SUCCESS for offhand shield visibility and spawn equipment**. The user reports the entity appears with the shield and that it works. It clones Test 02's host body/client setup with unique identifiers, uses the P11 Standard Bone Guard shield mesh (22 cubes), parents the item-first equipment bone to the exact copied `leftItem` anchor at `[-4.95, 10.15, -0.55]`, rebases every cube origin and per-cube pivot by that anchor, and declares `minecraft:allow_off_hand: true` plus `minecraft:wearable.slot = slot.weapon.offhand`. Its BP depends on the RP; fresh UUIDs let it coexist with Test 02. Package SHA-256: `fccf252173f3f7123f1a61a1a3ea62b2435a6a213ae0374796e5137c3adf77e8`. Exact source, checks and commands: `source/docs/SKELETON_PARENT_OFFHAND_SHIELD_TEST_03.md`. The user confirmed the offhand shield path works in-game. The sword is intentionally absent from Test 03 because it is a shield-only test; Test 02 is the separate sword-only test.
- **Skeleton Parent Attachment Test 04:** **USER-CONFIRMED MINECRAFT RUNTIME SUCCESS** (2026-12-14). The user reports that both separate main-hand sword and off-hand shield work together on one Standard Bone Guard and follow the looping arm-sweep animation. The assistant did not launch Minecraft; exact Bedrock version, Content Log cleanliness and detailed clipping review were not reported. MCADDON SHA-256: `986c856a21e13c9635354bcaf498b2e757d411cdfccb65f9ec63b4f669004b18`; source ZIP SHA-256: `81220d053cf37547a39d930f0ca287867dd42ba1337a9d9a538781cf68e8c6a1`. Exact record: `source/docs/SKELETON_PARENT_DUAL_ATTACHMENT_ANIMATION_TEST_04.md`. Preserve this exact package as a successful immutable checkpoint.
- **Next step:** user-test Test 05 Advanced and Test 06 Elite together. Test 06 includes a sword attachable-level flip/catch prototype that must be judged in-game. After both tier tests, extend the method to Dread Bastion and Dread Executioner with their exact approved host skeletons.



## F. User collaboration constraints

- Be direct, candid, and execution-focused.
- Do not address the user by name.
- Do not waste image-generation attempts.
- Do not redesign approved bodies.
- Do not repeat questions when the answer is already in project context.
- Keep one command per code block when providing commands.
- Do not claim runtime success without a real in-game test.
- Preserve a known-good checkpoint and use isolated experiments.


25. **Did not increment pack versions when re-importing Test 02 with Test 01's UUIDs.** Test 02 initially reused the same BP/RP header UUIDs and the same [1, 0, 0] versions as Test 01. Minecraft ignores an imported pack when its UUID and version are equal to the installed pack, so the user could accidentally keep testing Test 01 even though the archive contents were corrected.
   - Prevention: for an update, preserve the header and module UUIDs but increment BP/RP header and module versions (Test 02: [1, 0, 1]); update the BP dependency to exactly match the RP header UUID and version; inspect the manifests inside the final nested .mcaddon after rebuilding. Microsoft manifest documentation: https://learn.microsoft.com/en-us/minecraft/creator/reference/content/addonsreference/packmanifest?view=minecraft-bedrock-stable

26. **The first successful copied-skeleton attachment was not immediately captured as a reusable implementation recipe.** Test 02 finally worked in the user's game, but the assistant had not yet promoted the exact proven file pattern and transform math into mandatory project documentation.
   - Prevention: keep this section as the canonical copied-skeleton recipe in `AGENTS.md`. Treat Test 02 as immutable golden reference. Clone it for each controlled experiment; change one variable at a time. Clearly mark user-reported runtime confirmation separately from assistant-performed static checks.

27. **Test 04 dual-equipment + animated-arm attachment has now passed user runtime testing.** The initial static-only status was superseded by the user's 2026-12-14 report: "It fucking works". The user confirms the combined sword/shield and animated arm attachment test works in Minecraft. This is user-reported runtime success; the assistant did not personally launch the game. No exact Bedrock version, Content Log capture, or detailed clipping assessment was supplied.
   - Prevention / next use: preserve Test 04 as an immutable successful checkpoint. Reuse the proven copied-skeleton architecture, but copy the exact skeleton and hand anchors for every new host/tier. Do not generalize the result to every undead or every combat animation without testing. Record exact user-confirmed scope and do not invent unreported runtime details. Full record: `source/docs/SKELETON_PARENT_DUAL_ATTACHMENT_ANIMATION_TEST_04.md`.


28. **Advanced Bone Guard Test 05 is now built using the correct tier-specific host skeleton, not the Standard test skeleton.** Static checks passed for the P11 Advanced 45-bone/242-cube body, two 46-bone copied-skeleton attachables, exact rightItem/leftItem anchor transforms, separate main/offhand items, dual loot assignment, render-controller aliases, animation registration, fresh UUIDs, BP → RP dependency and nested archive integrity. Package MCADDON SHA-256: `4bbfe8354776886aa954e37553980f31725b8bfd2c7d5c5a0f73f627a149a81d`; source ZIP SHA-256: `5ab3d4616ff27586ef5a019aaddfde87752f9a6e850a14051289d11c9873f82e`. This is **static validation only**; it is not yet runtime verified.
   - Prevention / next use: keep Test 05 isolated and immutable. User-test Advanced body visibility, both equipment items, animation playback and hand-following before marking it successful. Preserve its exact Advanced skeleton and use each future tier's own skeleton/anchors. Do not claim the Elite sword flip/catch from the simple arm-sweep experiment. Full record: `source/docs/SKELETON_PARENT_ADVANCED_DUAL_ATTACHMENT_TEST_05.md`.


29. **Elite Bone Guard Test 06 built with exact Elite skeleton and an attachable-level sword flourish prototype.** Static checks passed for the P11 Elite 69-bone/325-cube body, byte-identical atlas, two 70-bone copied-skeleton attachables, 20-cube sword, 34-cube shield, exact rightItem/leftItem anchors, and all parent graph/mesh transform checks. Special care was required because the Elite shield's source mesh root pivot is nonzero ([-0.728, 0.868, 1.012]); preserve it as an offset from the hand anchor rather than flattening it to the anchor. The sword attachable declares its own animation and scripts/animate entry for a lift/full-turn/return-to-grip prototype; host animation separately braces the shield arm. Package MCADDON SHA-256: `ea17798b78f2a087fb41b7a6103a1164623f4601ff93866d457a1c3722b4673c`; source ZIP SHA-256: `4605cbd6e4ac269adeaf7089260f53fdde1ea0314b800d10bdd835e618419a19`. Combined Test 05 + 06 bundle SHA-256: `56677a6b34acf20556dc4e985c8816b239e81216778e81040217346a296b5c3a`. **Static validation only; not runtime verified.**
   - Prevention / next use: user-test Test 05 and Test 06 together. Confirm each tier's body and both items, animation playback and hand alignment. Specifically observe whether the sword attachable animation actually plays and returns to the grip convincingly; do not assume static JSON validation proves animation runtime. Keep Test 06 immutable. Full record: `source/docs/SKELETON_PARENT_ELITE_DUAL_ATTACHMENT_FLIP_TEST_06.md`.


30. **Advanced Test 05 and Elite Test 06 both passed the user's combined Minecraft test, including the Elite sword flourish (2026-12-14).** The user reported that both worked and explicitly singled out the flourish. This supersedes the earlier pending-runtime entries 28 and 29 for those exact prior test assets/packages. The assistant did not launch Minecraft. The user did not supply the exact Bedrock version, Content Log, or detailed hand/clipping observations.
   - Prevention / next use: keep Tests 05 and 06 immutable as user-confirmed checkpoints. The Elite visual mismatch against Standard/Advanced was then addressed in a separate Test 07 remodel. Test 07 preserves the exact Elite skeleton/hand anchors and prior sword/shield attachable geometry and animations, but changes the body geometry and atlas; therefore Test 07 still requires its own runtime test. Never transfer runtime confirmation from Test 06 to the remodelled body/texture.


31. **Elite Bone Guard Test 07 was rejected as a visual design, and Test 08 was rebuilt from the user's definitive Legion Captain specification.** Test 07's antlered / dark-armour body read as an awkward unfinished intermediate evolution rather than a prestigious perfected Bone Guard. The user selected a closed helmet, front-and-back deep-violet tabard, subtle insignia, and explicitly changed the dominant armour material to cold ivory / grey-white bone.
   - Prevention: Elite is the perfected Bone Guard immediately before Champion, not a hybrid or new creature. Bone-white armour must dominate; dark metal and obsidian are restricted to reinforcement, joints and undersuit. Do not reintroduce antlers, exposed skull, a cape, royal insignia or exaggerated proportions.
   - Test 08 uses the existing tier-specific Elite 69-bone rig and exact hand anchors, preserves separate sword/shield attachables and their animation files, and keeps Advanced Test 05 assets byte-identical. Static validation passed, including item/attachable/geometry references, copied skeletons, parent graph, hand pivots, loot assignment, animation registration, pack dependency/version and final MCADDON CRC. **Test 08 is NOT RUNTIME VERIFIED.** The user must test the exact delivered package in Bedrock before runtime claims are made.


32. **Test 08 misunderstood "bone-armoured captain" as extra skeletal/bone geometry and left a rear-neck gap.** User clarified they wanted a normal Bone Guard wearing manufactured armour, not a skeleton reinforced with more bones. User approved pale silver-steel armour.
   - Prevention: Treat armour as forged plate equipment fitted over the existing skeleton. Do not add bone growths, extra ribs or bony protrusions as armour. Ensure the neck protection forms a continuous 360-degree gorget/back-of-neck connection from helmet base to upper back; inspect rear and side views, not just front.
   - Test 09 adds a continuous rear neck shell, side wings, upper collar lip and back yoke; narrows the bucket-like helm and recolours armour to pale silver steel. Static validation only; no Bedrock runtime verification yet.


33. **Test 09 was rejected: the underlying model remained wrong.** The user explicitly said the model itself is the problem and requested a redesign. Do not treat this as another material/colour/neck-detail repair.
   - Prevention: Abandon Test 08/09 body geometry as a design foundation. Start a clean model pass from the established Bone Guard anatomy/rig, then design the captain silhouette and manufactured armour as one coherent model. Preserve proportionate skeletal anatomy and the separate-equipment attachment rig only where it does not constrain the body redesign.
   - Required direction: closed non-antlered helmet; compact, integrated neck/gorget with full rear coverage; shaped tapered cuirass rather than stacked square blocks; controlled shoulder silhouette; articulated matching arm and leg armour; clear waist transition; front/back deep-violet tabard; pale silver-steel manufactured armour with graphite recesses. No extra bone anatomy, no skeletal protrusions, no oversized helmet, no elongated limbs, no hybrid traits.
   - Do not ship another add-on until a geometry-only multi-angle preview has been inspected for silhouette, proportions, front/rear continuity and clean plate construction. Clearly distinguish preview/static validation from Bedrock runtime testing.


34. **Test 10 — clean-slate Elite Captain geometry draft.** This is the first full rebuild after Test 09 rejection, not a repair of Test 08/09 armour geometry.
   - Rebuilt armour as a new set of shaped, fitted plate groups: closed helm, continuous compact gorget, cuirass/backplate, smaller pauldrons, articulated vambraces/gauntlets, thigh/knee/greave/sabatons, split tassets, and front/rear violet tabard.
   - Preserved all original 69 rig bone names, parents and pivots (old failed armour bones retained empty for rig/attachable compatibility); added 24 new model bones. Existing hand anchors remain unchanged. Separate sword/shield attachables and animations are preserved from the Test 08 package.
   - New model geometry has 93 bones and 177 cubes. Geometry JSON parsed; package JSON parsed; MCADDON CRC passed; BP/RP version/dependency chain advanced to [1,0,3].
   - A simple front/back silhouette QA projection was generated, but it is only a bounds/layout check and does not simulate Bedrock bone transforms or provide a true rendered Blockbench preview.
   - **NOT RUNTIME VERIFIED OR USER APPROVED.** Do not claim this is final or visually validated. The next review must inspect a true 3D Blockbench render from front, rear and both sides; correct any silhouette/proportion issues before calling the design done.
   - MCADDON SHA-256: `1f9cfd9580ea86cd4e8c78d880f4e2fc16a1a5f6b02864659356ffe967f82bc3`.
   - Source ZIP SHA-256: `019715a23c07249987e71a6bf3c42c69cfc2f09e336b0036653fd7bb79552fb7`.
   - Blockbench ZIP SHA-256: `be4c2ba89a3680547a8dcf023e38c0bd29248293f218cdfa1e7bb61d4b8cd375`.


35. **Test 11/12/13 cult-knight redesign — maintain a single coherent brief and diagnose logs from evidence.** The user's explicit design is a fully armoured silver-white Bone Guard knight, dark blood-red cape, and a contrasting skull emblem on both chest and shield. Test 10 was rejected; do not reuse its model. Test 13 is a new candidate, not user-approved.
   - Test 13 retains original Elite 69-bone host rig/anchors and separate sword/shield attachables. It replaces the armour geometry with a closed great-helm, fitted breastplate, compact gorget, refined pauldrons, articulated limbs, red cape/lappets and heraldic shield.
   - Static audit passed: 27 JSON, 6 geometries, 346 bones total, 611 cubes, 611 explicit per-face UVs, no UV overflows, geometry ID uniqueness, client/texture/render-controller/animation/item/loot references, sword mainhand and shield offhand configuration, copied skeleton equality, manifest dependency and nested ZIP CRC.
   - Found and corrected a packaging bug during the Test 11 branch: the client entity was modified in memory but its bytes were not saved back into the pack file map. For every future build, assert the final archived client entity points at the actual new geometry identifier and texture, not merely that the in-memory object does.
   - Test 13 geometry-only preview is a simple cube projection and does not reproduce Bedrock bone transforms. It is not a true Blockbench/Bedrock render.
   - **The user's reported 42 warnings are not diagnosable from a count alone.** Request the exact Content Log file or screenshots and separate warnings from errors; never assert they were resolved by static JSON/ZIP checks.
   - Test 13 hashes: MCADDON 610cc3a25409abb496ccfeda765cbcb718c5fb0e1fc6db7949a1a15033c23fcf; Source ZIP 72924b829e3d7d343f2d02062cf91f79cbf01ff92a80f19ef5989bf10fdfce54; Blockbench ZIP c02d190543a7b2bee0a9a21dc41949c2b23857bf425ae7b53f40c6ef5c75cb08.


36. **Test 13 Cult Knight design approved; Test 14 integrates it into the complete five-entity progression.** The user explicitly approved the silver-white fully armoured Cult Knight with dark blood-red cape, closed helmet, and contrasting teal skull heraldry on chest and shield. This supersedes any earlier statement in prior design-candidate notes that Test 13 was not approved.
   - Prevention: preserve the approved appearance exactly. Do not launch another design iteration, recolour it, remove the cape/heraldry, or change its silhouette unless explicitly requested.
   - Test 14 was built from the exact P11 full-progression source package at version [1,0,10], retaining all original BP/RP UUIDs and incrementing header/module/dependency versions to [1,0,11]. Only the Elite body geometry, Elite atlas, Elite sword/shield attachable definitions/geometries, Elite client animation wiring, and pack manifests changed; the two animation files were added. Standard, Advanced, Dread Bastion and Dread Executioner assets remain byte-identical to the P11 baseline.
   - Static validation passed: 55 JSON files, 14 geometry files, entity/client matches, nine item/attachable chains, exact 69-bone Elite host rig and copied 70-bone attachable skeletons, animation bone references, parent graph, UVs, finite cube dimensions, manifests and final nested archive CRC. Final MCADDON SHA-256: 28199852d00750918daf6fcdcb9f721609e638418448d3d3323aeb7faa21f378. Full record: `source/docs/ELITE_BONE_GUARD_CULT_KNIGHT_TEST_14.md`.
   - **Not runtime verified:** no Bedrock launch was performed. The user's prior report of 42 warnings still cannot be diagnosed or marked resolved without the actual Content Log. Do not confuse zero static audit errors with zero Bedrock warnings.


37. **Dread Bastion Champion R12 — preserve approved body and keep the current stage presentation-focused.** Corrected R12 has 29 bones, 401 visible cubes, 16 locator maps and the unchanged 512×512 atlas. Removing only locator maps makes its geometry exactly equal to the exact integrated full-progression v1.1 source.
   - Source-approved anchors are rightItem [7.55,11.25,-2.72] and leftItem [-7.55,11.25,-2.72]. A former leftItem Y=13.7 draft was wrong and has been corrected.
   - Equipment locators: shield_front_ward [-7.55,11.218,-8.24] on leftItem; maul_ground_contact [7.55,21.4695,-2.72] on rightItem.
   - Equipment_01 maul / shield geometry, attachables and atlas match the source package byte-for-byte; both remain separate attachables.
   - Presentation target: near-motionless sentinel idle, shield presented as a defensive wall, maul head planted beside the model while the gauntlet holds the haft, and subtle Warding Teal shield-originating veil around the full silhouette.
   - Static presentation animations: maul_plant, idle_bastion_planted, maul_lift and idle_weapon_ready. Preview controller plants once then holds. Future active entity uses normal held maul; do not make it walk with the maul planted.
   - Abilities and combat moves remain deferred until the complete Bone Guard evolution tree is profiled. VFX concept and locators are ready, but active particle / emissive files and the shield guard-presentation animation are not included.
   - Static checks passed for geometry equality, anchors, locators, equipment bounds/bindings, animation references and ZIP integrity. No Blockbench app import or Bedrock runtime test was performed.

38. **Do not over-design abilities before the progression tree is profiled.** The user wants the entire Bone Guard evolution tree considered as a coherent system before individual Champion / Legendary ability kits are defined.
   - Prevention: in early model stages, focus on the approved silhouette, signature idle, equipment presentation, locomotion foundations, magical visual language and non-ability animations. Record ability ideas only as deferred placeholders when needed; do not turn them into staged ability designs, mechanics, or animation sequences before the full tree profile.
   - For Dread Bastion now, the shield-originating ward veil and planted-maul sentinel pose are the immediate defining features. Keep the normal held-maul state separate for future live-entity behaviour.


39. **R12 source comparison must use the exact integrated package; anchor-only differences are still geometry changes.**
   - A prior validation compared R12 to a stale exported Bastion body and missed a changed `leftItem` pivot. That allowed an incorrect “anchors unchanged” assertion to pass.
   - Prevention: compare against the exact current full-progression archive member, strip only the deliberately added locator properties, then perform a full object equality check. Explicitly print and assert each item anchor pivot in the audit. Never infer unchanged anchors from bone names or a copied source file.
   - For the Dread Bastion host, the approved anchors are rightItem [7.55, 11.25, -2.72] and leftItem [-7.55, 11.25, -2.72]. Any difference requires an explicitly approved rig change.


40. **Dread Bastion maul planted-contact estimate corrected from exact cube bounds.** An earlier calculation used a guessed head point at local Y=10.5975 and a -0.65 attachment translation. The actual Equipment_01 maul geometry's outer head cube plane is local Y=10.2195. With the approved rightItem pivot Y=11.25 and a 180° local-Z rotation, that plane moves to Y=1.0305. The correct nominal planted offset is -1.0305, and maul_ground_contact is [7.55,21.4695,-2.72]. The prior point [7.55,21.8475,-3.36125] and -0.65 settle are invalid.
   - Prevention: derive contact points from exact cube coordinates and transformed extrema of the actual attachable mesh, not a prior summary, screenshot guess or approximate bound. Assert the contact locator matches the measured head plane and recalculate the offset from the source-approved anchor.
   - Runtime boundary: the static calculation places the head plane at nominal Y=0. Actual hand seating, parent-bone transform, floor contact, clipping and animation playback still require Blockbench / Bedrock visual testing.


41. Dread Bastion presentation pass 02 — implement a staged ward pulse without overstating the result. Added a 3-degree shield wrist settle/hold animation and two locator-bound one-shot particle effects. The animation controller stages shield/chest, upper-body and lower-body glyph pulses in sequence to imply a shield-originating wave. A custom angular glyph texture is used; emission counts are bounded.
   - Keep the approved shield geometry and attachable separate. Do not force a dramatic wrist/arm angle without visual inspection of the actual model.
   - The current ward is a particle-glyph approximation, not a continuous geometric forcefield, shader or emissive armor pass. Do not describe it as a full mesh shield.
   - Integrated preview .mcaddon packages the source progression BP with updated RP geometry/client/animations/particles. BP and RP versions/dependency are aligned at 1.0.1.
   - Static JSON parse, package CRC and reference checks pass. No Blockbench app import or Bedrock runtime test was performed. Require in-game inspection of shield facing, particle visibility, locator alignment, Content Log and Android performance before calling the visuals final.


42. Dread Bastion R12 presentation pass 03 — separate model magic from shield veil and correct content-log / physics faults.
   - User explicitly distinguished built-in model glow/orb effects from the shield's separate subtle full-body particles. Never use the same locator-bound glyph particles for both. Keep dedicated model-orb effects at eye/chest locators; make the shield veil a low-count entity-AABB surface emitter distributed around the whole body.
   - Reported texture.enchanted / material.enchanted warnings come from controller.render.item_default expecting those aliases. Define both aliases on affected attachables, mapped to their existing default material/texture unless a real glint asset/material is intentionally implemented.
   - Correct all Bone Guard attachable geometry IDs to the exact IDs inside their geometry files. Keep equipment geometry under models/entity/ so Bedrock discovers it; a correct identifier in an unscanned folder still produces geometry-not-found errors.
   - Bastion previously had gravity and collision disabled and no knockback resistance. For the immovable preview guardian, enable physics collision/gravity and set minecraft:knockback_resistance to 1.0. Verify this in-game; static configuration is not a runtime test.
   - Lowered the planted shield attachment 1.25 model units as a conservative correction without remodeling the approved shield or body. Confirm grip, orientation and clipping from front/side/rear screenshots before further adjustment.
   - Pass 03 static JSON, geometry-reference and ZIP CRC checks pass. No Minecraft import/launch, Content Log recheck, particle rendering or Android performance test has yet occurred.


43. Dread Bastion Pass 04 — missing custom equipment and animation/effect refinement.
   - A custom item in a mob equipment loot table must expose its intended equipment slot. The previous Bastion maul and shield item definitions did not declare `minecraft:wearable`, so the loot table could not reliably equip them into the intended mainhand/offhand slots. Add mainhand wearable to maul and offhand wearable to shield; retain `minecraft:hand_equipped` and `minecraft:allow_off_hand` as appropriate. Confirm in-game; do not call static config a runtime fix.
   - Keep the shield sigil pulse as its own subtle effect at `shield_front_ward`; keep full-body veil as AABB surface motes; keep eye/chest model orbs separate. Never conflate these three visual channels.
   - Add only a one-time restrained cape settling motion during initial setup. Do not add looping body sway, breathing bob or combat abilities to the fortress-like Champion idle.
   - Pass 04 preserves approved body/atlas/equipment meshes byte-for-byte and passes JSON, geometry ID/reference, animation/effect/locator reference and ZIP CRC checks. Runtime item equip, particle/animation rendering, shield grip and Android performance remain unverified.


44. **Pass 04 runtime regression — static validation missed known render, particle, knockback and equipment-pose failures.** User imported Pass 04 and reported these exact Bedrock Content Log errors: all six Standard/Advanced/Elite Bone Guard sword/shield attachables using `controller.render.item_default` report missing `texture.enchanted` and `material.enchanted`; Bastion ward particles report unknown `variable.particlerandom1` and `variable.particlelifetime`. The Bastion preview also no longer moves when hit, the maul sits at the shoulder, and the shield is underground.
   - **Confirmed source cause — alias regression:** the six Pass 04 Bone Guard attachable JSON files define only `materials.default` and `textures.default`. They do not define the `material.enchanted` / `texture.enchanted` aliases required by the shared item_default render controller. This directly contradicts the Pass 03/04 release notes. Future audits must parse every attachable that references `controller.render.item_default` and assert both aliases exist, plus validate their target values.
   - **Confirmed source cause — immovable preview:** Bastion BP entity sets `minecraft:knockback_resistance.value = 1.0`. That prevents hit knockback and conflicts with the user's expected movable preview. Do not use 1.0 as a generic “prevent launch” setting. Preserve normal physics and choose a tested partial resistance only if the user asks for reduced launch; runtime hit response must be verified.
   - **Particle root cause still requires exact Bedrock-version validation:** Pass 04 particle expressions use `variable.ParticleRandom1` and `variable.ParticleLifetime`, while the user's runtime reports lowercase unresolved variable names. Do not assume case changes alone solve this. Remove optional random-size dependency or use documented particle variables for the target Bedrock version; statically lint all Molang expressions and verify Content Log after import.
   - **Equipment placement failure:** Pass 04 retained the unverified planted maul rotation/translation and shield `leftItem` lowering. Static AABBs and locator calculations do not reproduce the runtime copied-skeleton attachable transform. Do not ship a claimed placement correction based only on static bounds. Compare against the user's actual front/side/rear runtime screenshots and the proven Test 04 attachment recipe; inspect copied host skeleton, parented mesh bone, pivots, and animated host bones before changing offsets.
   - **Golden-reference requirement:** before editing any Bone Guard or Bastion attachable, inspect and compare the exact user-confirmed Test 04 dual-attachment implementation. Do not substitute the earlier Molang item-slot binding method where the proven copied-host-skeleton/parented-item-bone recipe applies. Preserve Test 02/03/04 immutable packages.
   - **Release gate added:** every attachable using item_default must pass alias assertions; every particle Molang identifier must pass target-version lint; preview physics must have an explicit intended knockback test; each equipment slot must be force-equipped and then auto-equipped separately; both hands must be inspected in a moving/animated pose; planted weapon contact and shield clearance require in-game screenshots. Build the final archive and re-open/audit the exact delivered bytes. Static success must never be described as runtime success.
   - **Pass 04 is rejected as runtime-failed.** Do not label it fixed or build Pass 05 by stacking arbitrary offsets. Correct the render aliases, particle expressions and knockback configuration independently; resolve equipment transforms from runtime evidence. Preserve approved R11 body, texture, maul and shield meshes unchanged.


45. **Pass 04 diagnosis correction — restore the proven attachment architecture and audit the exact shipped source, not release-note claims.** A fresh inspection of the saved v1.1 source archive and current repository records establishes additional facts that were missed in the first response to the user's runtime report:
   - The actual six production Bone Guard attachables in the v1.1 source each reference `controller.render.item_default` but define only `materials.default` and `textures.default`. Therefore the reported enchanted-alias errors are reproducible from the real source. The earlier Pass 03/04 notes claiming these six attachables had aliases were not verified against the exact delivered archive. Add `material.enchanted` mapped to the same valid material as `material.default`, and `texture.enchanted` mapped to the same valid texture as `texture.default`, on all six actual files. Assert all six in the final packaged archive.
   - The Dread Bastion Maul and Great Bulwark Shield attachables still use the older single-root `q.item_slot_to_bone_name(context.item_slot)` binding. The immutable user-confirmed Test 04 implementation proves the copied-host-skeleton / mesh-first / parented-item-bone recipe for dual attachments on an animated host. Extend that exact recipe to Bastion: copy its own exact 29-bone host skeleton, strip host cubes only, add a mesh bone first parented to the correct copied `rightItem` or `leftItem`, and rebase every equipment cube origin and per-cube pivot by that anchor. Do not use Test 04's Bone Guard pivots; Bastion's own pivots are rightItem [7.55,11.25,-2.72] and leftItem [-7.55,11.25,-2.72].
   - Preserve the exact user-confirmed Test 04 package as an immutable runtime golden reference. Its successful runtime result is user-confirmed, even though the assistant did not launch Minecraft. Do not mislabel it as static-only.
   - The Pass 04 source archive is not present in the current working container. The earlier response's claim that it had inspected the exact Pass 04 attachable JSON was unsupported. Future repair work must materialize the actual saved source/package, inspect the exact nested archive bytes, and only then identify file-level causes. Never claim an exact artifact was inspected if only a README, summary, or hash manifest was available.
   - Particle variables must be checked against the actual target-version particle Molang context. Do not guess a case-only correction. Prefer removing optional random-variable dependencies when unnecessary, use only documented particle-context variables, lint every expression, then inspect the in-game Content Log. A static JSON parse is insufficient.
   - Knockback: a value of 1.0 is incompatible with the user's expected movable preview. Restore ordinary physics and omit full resistance unless a tested lower value is explicitly required. Test actual hit response in Bedrock.
   - Equipment placement: the maul-at-shoulder and shield-underground report proves the current transforms are wrong. Rebase equipment to the copied hand anchors and remove unverified attachment-space offsets/armature tricks first. The planted pose must be solved as an animation of the actual copied hand anchor, with front/side/rear runtime screenshots required before declaring the grip and floor contact correct. Do not apply another arbitrary offset based on an unrotated AABB.
   - Release gate: run assertions on all six aliases, both Bastion copied skeletons (29 host bones plus one mesh bone), exact parent anchors, translated cube origins AND cube pivots, acyclic hierarchy, item/loot slots, particle Molang variables, physics values, final nested archive contents and ZIP CRC. Keep the approved R11 body, atlas, maul and shield meshes unchanged. Report static validation separately from Blockbench import and Bedrock runtime. Pass 04 remains rejected.


46. **Dread Bastion R12 Pass 05 recovery — copied-host attachment conversion and exact-package regression repair.**
   - Base: the exact user-uploaded Pass 04 MCADDON and approved Full Progression v1.1 source ZIP. Pass 04 remains rejected and immutable.
   - Added missing `materials.enchanted` and `textures.enchanted` aliases to all six production Bone Guard sword/shield attachables, mapped to their valid existing default resources.
   - Converted Bastion maul and shield attachable geometries to mesh-first / copied-host-skeleton / parented-item-bone. Each carries the exact 29-bone R12 Bastion skeleton (host cubes stripped; bone metadata and locators retained), with maul mesh parented to `rightItem` and shield mesh parented to `leftItem`.
   - Rebased every equipment cube origin and every existing per-cube pivot by Bastion's own exact anchors: maul/rightItem [7.55, 11.25, -2.72]; shield/leftItem [-7.55, 11.25, -2.72]. Inverse-translation assertions confirm original cube dimensions, UVs, rotations and mesh fields are unchanged. Do not use Bone Guard anchors.
   - Removed `minecraft:knockback_resistance: 1.0`; retained health, collision, gravity, persistence and equipment setup.
   - Corrected particle-context variable identifiers to documented Bedrock names `variable.particle_age`, `variable.particle_lifetime`, and `variable.particle_random_1`; the previous identifiers omitted underscores. Do not replace this with case-only edits. Microsoft particle Molang integration documents these exact variables.
   - BP/RP header and module versions advanced to [1,0,3], with exact BP -> RP dependency alignment.
   - Static validation: 57 pack JSON files parsed; 100 assertions passed, 0 failed; R12 body and atlases preserved; original maul/shield meshes byte-identical before rebase; copied skeletons and parent graphs valid; final outer MCADDON and nested MCPACK CRC/JSON checks passed; complete source ZIP CRC passed.
   - **Pass 05 is STATIC VALIDATION PASSED only. NOT Blockbench application-import verified and NOT Minecraft runtime verified.** In-game hand grip, shield clearance, planted maul contact, animated hand-following, particles, knockback response, Content Log and Android performance remain unverified. Require screenshots and Content Log from the exact Pass 05 package before further transform edits.


29. **Assumed animation curves could use unsupported spline interpolation.** Pass 06 review confirmed the Bedrock animation reference describes linear interpolation between keyframes. Using an unverified `catmullrom`/spline setting would introduce an unsupported or uncertain animation property.
   - Prevention: approximate eased motion with additional, time-sampled keyframes using linear segments. Preserve known start/end transforms, keep the Bastion's sentinel idle motionless, and verify the final animation JSON. State clearly that smoothness is a static design intention until observed in Minecraft.


## 47. Dread Executioner Pass 04 halberd rendered underground — copied-skeleton correction
- User reported the Pass 04 Dread Executioner halberd was below terrain. Exact Pass 04 source inspection confirmed the halberd geometry had only one `root` bone, pivot `[0,0,0]`, and `binding: q.item_slot_to_bone_name(context.item_slot)`. The exact host geometry has 32 bones; `rightItem` is parented to `dread_right_hand` at `[1.85,19.2,-3.72]`.
- The weapon cubes are authored around local origin (shaft spans roughly Y=-14.55 to +13.4). If the custom-entity slot binding does not resolve to the host hand, the weapon remains around the entity/world origin, explaining the below-ground shaft. Do not fix this with a speculative world-space Y offset.
- Pass 05 replaces the dynamic single-root binding with the proven Test 02–04 method: first-listed 44-cube mesh bone parented to `rightItem`, exact 32-bone Executioner host skeleton appended with host cubes removed, mesh bone pivot equal to the actual anchor `[1.85,19.2,-3.72]`, and every cube origin plus explicit per-cube pivot rebased by that exact vector. Preserve mesh rotation `[0,0,-31.09731]`, sizes, UVs, cube rotations and weapon texture. Keep the eight weapon locator offsets grip-relative on the mesh bone; do not apply cube-space translation to bone-local locator offsets.
- Pass 05 static checks and packaging passed; Minecraft runtime and Blockbench import remain unverified. User confirmation is required before calling the underground-weapon issue fixed.
- Prevention: for each new host, use that exact host skeleton and anchor. Never copy Bone Guard pivots to Executioner. Never treat JSON parsing or archive integrity as proof of in-game hand placement.


## Pass 06 user-reported visual defects — prevent repeat
- User confirmed the weapon is visible and likes its crescent curve, but reports no substantial rear/back surface (reads as a curved outline) and face/head clipping because it is held too close to the Executioner's head.
- Prevention: do not treat a front silhouette or cube count as proof of a complete 3D blade. Inspect front, side, rear and three-quarter views; confirm blade thickness, back-face coverage, spine continuity and socket transition. Check clearance against the actual frozen head/face volume, not just the hand anchor. Validate both hand contacts after any pose adjustment.
- Never solve clipping with a guessed global translation. Inspect actual Pass 06 geometry, host skeleton, anchors and pivots first. Keep the approved crescent profile and frozen body. Require user visual/runtime acceptance before starting attack animations.


## 48. Failed to search the full Library and incorrectly claimed the approved R12 Pass08 source was unavailable
- During Approved Legion consolidation, I initially searched GitHub text paths and only a narrow subset of Library results. I then told the user that the R12 Pass08 source ZIP and MCADDON were inaccessible, despite the exact files being present in the user's Library.
- Correct recovery: paginate the full Library listing (598 entries) and locate `Dread_Bastion_R12_Presentation_Pass_08_Source.zip`, the matching MCADDON, RP MCPACK and checksum manifest. The exact source ZIP SHA-256 is `e4a666042c0a23bd728fda2a86acace74fd75260e996ce63b86820fa9fa68a4d`; its embedded package checksums match the delivered Pass08 manifest. The Test14 source archive was also recovered.
- Root cause: prematurely treating a failed narrow search as proof of absence; not paginating Library results and not checking earlier generated deliverables or exact filenames.
- Prevention: when a user says a source was previously supplied, search current conversation attachments, then paginate the full Library listing and inspect exact filenames before declaring it missing. Search the repository and source history as corroboration, not as a substitute for Library recovery. Never ask the user to re-upload before exhausting those sources.
- Outcome: Pass08 source recovered and used unchanged. All 21 Bastion production assets in Approved Legion 1.0.12 are byte-identical to Pass08 inputs. The package is statically validated; runtime remains untested.


## 49. Dread Lord Pass26 user rejection — dangling face cubes and leg armour discontinuity
- User rejected Pass26 after identifying white blocks hanging from the face, visible gaps between the leg armour and poor overall refinement. Static JSON/UV/package checks did not detect these visual defects.
- Root causes: the head had been replaced with a crude cuboid vault and then layered with numerous small facial cubes; the lower-body builder appended extra thigh/greave blocks without rebuilding the complete joint assembly; the offline renderer showed isolated geometry but no visual-quality gate prevented delivery.
- Prevention: preserve the Champion skull/jaw as the source of identity; avoid adding small isolated facial cubes; inspect the head/antler root overlap; rebuild thigh, kneecap, greave and boot as one continuous overlapping assembly rather than appending independent plates; assess silhouette, material hierarchy and all four views before declaring a candidate ready. Cube count and static checks are not visual polish.
- Recovery: Pass26 is rejected and immutable. Pass27 reconstructs the skull/jaw from Champion geometry, removes tiny dangling face details, adds fitted crown-root collars, widens the neck bridge, reshapes torso/chest and rebuilds continuous lower-leg assemblies. Pass27 remains a candidate until Blockbench import and user review.


## 50. Dread Lord Pass27 crown roots remained visually detached in diagnostic review
- Follow-up four-view inspection of the Pass27 diagnostic showed the antler bases still appeared separated from the skull crown due to depth placement and insufficient overlap on the visible face.
- Prevention: do not infer attachment from Y/X overlap alone. Check depth (Z) overlap between antler root cubes, crown socket geometry and skull surfaces. Bring crown sockets to the same visible depth plane, then check front/three-quarter/rear views. Record structural overlap checks and keep actual Blockbench import separate.
- Pass28 brings antler roots forward and adds forward-facing crown sockets with verified positive Y/Z overlap. This is a static geometric check only; Blockbench GUI import and Minecraft runtime remain NOT TESTED.


## 24. Rebuilding instead of making surgical repairs (Dread Lord Pass27–Pass28)

**Failure:** After the user asked for a few corrections, the assistant repeatedly treated each pass as a broad redesign. Pass28 changed the face, antler placement and arm armour while failing to solve the body's visible discontinuity. The user explicitly rejected Pass28.

**Prevention:** When a user identifies a small set of defects, freeze the latest working baseline and patch only those components. Before delivery, run a structural diff against that baseline and require the changed-bone/component list to match the requested scope. Any unrelated geometry, UV, pivot, material or hierarchy change is a regression and must be reverted. A candidate is not approved merely because static checks pass. For this workstream, Pass28 is rejected; Pass27 is the immutable repair baseline; Pass29 changed only `dl_sovereign_waist` by appending exactly three overlapping pelvis/hip bridge cubes. The strict diff must confirm that all other bones and all pre-existing waist cubes remain unchanged. Do not describe Pass27 as approved.
