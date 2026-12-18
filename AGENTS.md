# PROJECT CONTINUITY — READ THE TIMELINE FIRST

Before every task, read [PROJECT_TIMELINE.md](PROJECT_TIMELINE.md). It is the single chronological source of truth for recent work, active task, file map and next steps. The active user-directed task is **Legendary Executioner v63 B — Primal Sovereign Pass 05 runtime review**. Pass 04 was rejected by the user's in-game review; preserve Pass 05 as a static-pass candidate until the user verifies it in Bedrock. Preserve the selected v60 character and v63 Greatblade exactly; Pass 04 presentation refinement and the core-pulse alias fix are statically built, and user-side Bedrock review is the next gate.

---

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

## 2A. Dread Executioner Legendary — The Dread Lord

- The user-approved Legendary direction is a regal sovereign / monstrous beast-warrior hybrid, evolved directly from the Dread Executioner Champion.
- Preserve the Champion's beast-skull identity, hinged jaw and recognizable branching antlers. Crown detailing must integrate around the antler bases and must not obscure the skull.
- Approved armour: ornamental and segmented, not excessively bulky. Approved cloth: armoured shoulders plus flowing rear mantle and split front tabard.
- Approved ornamentation hierarchy: silver filigree primary, carved bone secondary, restrained crimson Blood Omen focal markings. Palette remains near-black obsidian, cold silver/gunmetal, cold grey-white bone, dark violet and restrained crimson.
- **Build order is mandatory: complete Legendary base body first; separate halberd/equipment afterward.** Never fuse the halberd into the body or start with equipment extraction.
- Start from the preserved Dread Executioner Pass13 source archive. Build in a separate uniquely identified preview candidate; never overwrite Pass13 or the frozen Champion.
- Height target is approximately 15–20% above Champion while remaining broad and proportionate. Check the complete silhouette from front, side and rear; do not equate cube count with visual quality.
- Pass01 preview command: `/summon gravebound:dread_lord_legendary_preview`.
- Static geometry diagnostics are not Blockbench screenshots or Bedrock runtime proof. Record Blockbench GUI import and Minecraft runtime as NOT TESTED until actually performed.

## 2B. Legendary Executioner v63 B — Primal Sovereign Pass 01

- The chosen visual candidate is frozen: v60 B Primal Sovereign character + v63 Greatblade. Do not redesign, recolour, rescale, or replace either during animation work.
- Exact source: character 49 bones / 262 cubes / 512×512; Greatblade 8 bones / 762 cubes / 512×512.
- Pass 01 preview entity: `gravebound:primal_sovereign_legendary_preview`. Summon: `/summon gravebound:primal_sovereign_legendary_preview ~ ~ ~`.
- Separate item/attachable: `gravebound:primal_sovereign_greatblade_v63`; mainhand slot.
- Pass 01 attachable includes the exact 49-bone v60 host skeleton. The weapon mesh parent is first and intentionally references copied `rightItem`, which is parented to `calamity_right_hand` at [7.7,18.3,-3.4]. Rebase every weapon cube origin and explicit cube pivot by that exact anchor. This forward reference is the documented/proven copied-host-skeleton pattern; validate all parents resolve and graph is acyclic, not array order.
- Pass 01 Sovereign idle is a 3.6-second loop on 12 non-arm bones. Do not animate arms/hands/`rightItem` in idle; keep the right-hand attachment steady.
- **Single-hand grip constraint:** the left-hand pivot [-7.4,18.3,-1.8] is too far from the short Greatblade grip at the right-hand anchor [7.7,18.3,-3.4]. Do not force an impossible two-hand reach, create a fake left-hand anchor, or change the frozen model. Current approved implementation uses a right-hand carry.
- Pass 01 static audit passes JSON, IDs/paths, BP→RP dependency, copied-skeleton hierarchy, parent cycles, cube dimensions/UV bounds, texture byte identity, animation references and archive CRCs.
- Pass 01 is **NOT** Blockbench GUI-import verified or Minecraft-runtime verified. The next gate is user-side Android Bedrock inspection of body rendering, Greatblade attachable/hand-following, idle playback, clipping/culling and Content Log. Only after that review should locomotion and attacks be implemented.
- Preserve separate historical assets and never claim static validation proves visual rendering, attachment movement, Android performance or runtime success.

## 2C. Primal Sovereign v63 Pass 04 — legendary presence and particle alias closure

- Pass 04 is the latest presentation candidate; it supersedes Pass 03 for user-side testing. It preserves the frozen v60 B character and v63 Greatblade geometry/textures byte-for-byte.
- Pack version 1.0.3; preview entity remains `gravebound:primal_sovereign_legendary_preview`.
- Pass 03 omitted the `core_pulse` alias from the body client entity even though the body animation timeline fired that alias at `soul_core`. Pass 04 adds `core_pulse: gravebound:primal_sovereign_core_pulse`. Future audits must validate every effect alias used by entity animation timelines, body animation controllers, attachable timelines and attachable controllers against their matching entity/attachable particle-effect maps.
- Pass 04 uses a 5.2-second, 21-bone Sovereign Presence loop; the separate Greatblade channel pulse remains 2.6 seconds. Seven custom particle emitters remain bounded (sum of maximum steady-emitter capacities: 21).
- Chest core, eye, crown, foot and Greatblade locators are the only attachment points for these ambient effects. Keep particles restrained and Android-conscious; do not convert the design into a full-body particle cloud.
- Do not alter approved model geometry or base textures as part of animation/magic refinement. The Greatblade stays a separate attachable parented to `rightItem`; the frozen left-hand pivot still cannot reach the authored short grip, so do not force a two-handed pose.
- Pass 04 static validation: 24 JSON files; manifests/dependency, entity/item/attachable chain, unique names/parent acyclicity, geometry dimensions/UV bounds, animation bone references, particle alias and locator closure, original texture hashes, 64×64 particle sprites, and nested archive CRCs pass.
- Pass 04 is NOT Blockbench GUI-import verified or Minecraft-runtime verified. The next gate is user-side Android Bedrock review of breathing/head/tail movement, chest ring pulse, eyes/crown/foot magic, Greatblade channel energy and right-hand follow-through. Check Content Log and particle/weapon clipping. Do not claim visual success until the user verifies it in game.
- Pass 04 files: `Primal_Sovereign_v63_Pass_04.mcaddon`, `Primal_Sovereign_v63_Pass_04_Source.zip`. GitHub release record: `source/releases/legendary_executioner_primal_sovereign_v63_pass_04/`.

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

## 5A. Milestone documentation is mandatory
After every completed milestone, before starting the next one:
1. Update `PROJECT_TIMELINE.md` with what was completed, exact files changed, validation level and the next action.
2. Update `PROJECT_MASTER_RECORD.md` with durable technical findings and changed status.
3. Update `PROJECT_PROGRESS_2026-12-15.md` with the short current pointer.
4. Update the relevant specialist plan, release README and audit/checksum records.
5. Fetch each changed GitHub file again and verify the committed content. Never rely on a successful commit response alone.
6. Preserve older passes as immutable history; do not rewrite them to pretend later work existed earlier.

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

**Test 05 Advanced is USER-CONFIRMED WORKING IN MINECRAFT as part of the combined Test 05 + Test 06 add-on (2026-12-14).** The user reported that both Advanced and Elite worked in-game. This supersedes the original static-only status for Test 05. The assistant did not run Minecraft; exact Bedrock version, Content Log output, and detailed clipping/alignment observations were not supplied. The exact technical record and original package hashes remain in `source/docs/SKELETON_PARENT_ADVANCED_DUAL_ATTACHMENT_TEST_05.md`.

Preserve the original Test 05 assets and the combined package checkpoint. Test 07 includes the same Advanced assets unchanged, but the new combined remodeled package still requires a separate in-game test.


## 3D. Elite Bone Guard dual attachable + sword flourish — Test 06

**Test 06 Elite dual attachables + sword flourish is USER-CONFIRMED WORKING IN MINECRAFT as part of the combined Test 05 + Test 06 add-on (2026-12-14).** The user explicitly confirmed that the Elite flourish worked. The assistant did not run Minecraft. Exact Bedrock version, Content Log output, and detailed grip/clipping observations were not supplied. Original exact package details and static checks remain in `source/docs/SKELETON_PARENT_ELITE_DUAL_ATTACHMENT_FLIP_TEST_06.md`.

Preserve Test 06 as an immutable successful checkpoint. Test 07 uses the same attachment geometry, sword/shield assets, and animation files with a remodelled Elite body/atlas. The new Test 07 package is only statically validated and still requires in-game visual verification.


## 3E. Elite Bone Guard visual remodel — Test 07

**Test 07 is built and statically validated; NOT RUNTIME VERIFIED.** It combines the unchanged Advanced Test 05 with a remodelled Elite body and cool-rebalanced Elite atlas. The Elite host retains the exact P11 69-bone skeleton metadata and exact `rightItem` / `leftItem` anchors. Its skull/jaw bones remain in the hierarchy, but exposed anatomy cubes are removed beneath a sealed crowned helm. The cuirass, pauldron layers, and helmet geometry are rebuilt; the atlas follows cold bone/steel, near-black obsidian, and dark violet. The separate Elite sword/shield geometry, copied attachable skeletons, equipment transforms, item definitions, loot table, render controller, shield-brace animation, and sword flourish animation are preserved. Advanced Test 05 assets are byte-identical to the prior combined package. Package versions were incremented to `[1,0,1]` under the same BP/RP UUIDs for Bedrock update recognition. Full hashes, checks and commands: `source/docs/ELITE_BONE_GUARD_REMODEL_TEST_07.md`.

Do not claim the remodelled Elite renders correctly until the user imports Test 07 and confirms the body, equipment, shield brace and sword flourish in-game. The prior user-confirmed Test 06 flourish does not prove the new body/atlas is free of clipping or texture issues.


## 3F. Elite Bone Guard Legion Captain remodel — Test 08

**Test 08 is the current bone-armoured Elite Legion Captain direction.** It supersedes Test 07 as the intended visual direction. Test 07's antlered / dark-armour remodel was explicitly rejected by the user as an awkward incomplete evolution; do not continue that appearance.

User-approved design specification:
- Elite is the perfected Bone Guard immediately before Champion: a disciplined, intimidating Legion Captain, not a different species or hybrid.
- Main armour is cold ivory / grey-white bone. Black is only a restrained articulation / undersuit colour; it is not the dominant armour material.
- Fully enclosed tapered greathelm, narrow separated eye slits, no exposed skull, antlers or horns.
- Deep-violet front-and-back tabard; no cape.
- Subtle engraved Legion insignia; no royal or oversized glowing crest.
- Complete overlapping bone cuirass, layered shoulders, arms, faulds, thighs, knees, greaves and sabatons. Keep proportions grounded and recognisably Bone Guard.
- Separate sword and shield attachables remain separate; preserve the proven dual-hand attachment and sword flourish implementation.

**Test 08 static validation passed; NOT RUNTIME VERIFIED.** It is a single combined `.mcaddon` containing the existing Advanced Test 05 and the remade Elite Test 08. Host retains 69 bones and exact hand anchors: rightItem [5.32, 10.633000000000001, -0.22000000000000003], leftItem [-5.5440000000000005, 11.01275, -0.6050000000000001]. Both copied attachable skeletons match the host; sword/shield item chains, loot assignment, animation registrations, manifests and nested archive passed static checks. Only expected Elite visual files, client entity and pack manifests changed; Advanced Test 05 assets remain byte-identical to Test 07 source.

Package: `Gravebound_Elite_Bone_Guard_Captain_Test_08.mcaddon`
MCADDON SHA-256: `a83787538228181c698f98010a756790744e01eb16eb37cb1a3b1e74d2d79801`
Source ZIP SHA-256: `635a0bd5b1c543fb4564f0a84c9cf6671dd883f512bb7baf986b99bedd475e11`
Blockbench geometry/texture ZIP SHA-256: `f1d7b9aa7c831233635c39cbc1529a9c34158b44b9d43fe1c98d87be94ff0036`
Entity: `gravebound:bone_guard_elite_dual_flourish_test`
Geometry: `geometry.gravebound.bone_guard_t1_elite_captain_test08`
Pack versions: [1, 0, 2].

Do not call Test 08 runtime-successful until the user imports this exact package and reports the body, attached equipment and animations in Minecraft Bedrock. The assistant performed static file/package checks only.


## 3G. Elite Bone Guard Captain — Test 09 silver-steel correction

Test 09 corrects the user's specific critique of Test 08: the neck's rear was visibly missing, and the armour looked like extra bone growth layered onto the skeleton rather than manufactured armour. The user approved a pale silver-steel armour palette.

- Armour is now cold pale silver steel with graphite recesses and the existing deep-violet cloth accents. Do not interpret "bone-armoured" as adding extra bone anatomy or bone protrusions.
- Added a continuous rear neck shell and side protection integrated into the gorget, plus an upper rear collar lip and shoulder-to-back yoke. This closes the back-neck gap between helmet and upper back.
- Narrowed the helmet shell and added side cheek/temple plates to soften the square bucket silhouette.
- Preserved the 69-bone host rig and exact hand anchors. Equipment attachable skeleton metadata (name, parent, pivot, rotation) still matches the host; mesh bone remains first.
- Sword/shield separate attachables and their animation files were not modified. Advanced Test 05 assets were not modified.
- Static checks: all package JSON parsed; MCADDON ZIP CRC clean; 69 host bones; exact right/left hand anchors; both 70-bone attachables contain 69 copied skeleton bones with matching hierarchy metadata; client entity identifier resolves.
- **Test 09 is NOT RUNTIME VERIFIED.** User must inspect neck coverage from rear and sides, armour material appearance, equipment alignment, animations and Content Log in Bedrock.

Files: `Gravebound_Elite_Bone_Guard_Captain_Test_09.mcaddon`, `Gravebound_Elite_Bone_Guard_Captain_Test_09_Source.zip`, `Elite_Bone_Guard_Captain_Test_09_Blockbench_Files.zip`.
MCADDON SHA-256: `c33ae817e165dae35411f3ae1bb61ac4665aa4129682707116cdcfadb265946f`.
Source ZIP SHA-256: `67f848be81f0b28ef1e61348364c01e561b6efbf608ca26547eef65a09d88c`.
Blockbench ZIP SHA-256: `e7149ea4b35d1094cf8da67298fd4f29e6d4ad93261ed5512ad9511760a3d400`.


## 3H. Elite Bone Guard Cult Knight — Test 13 design candidate

The user's current direction is a grounded, fully armoured cult knight: silver-white manufactured plate, dark blood-red cape, and a contrasting teal skull emblem on chest and shield. Keep the established Bone Guard / Minecraft design language; do not drift into a spectral, monstrous, or over-ornamented character.

Test 13:
- Rebuilt the closed great-helm with a tapered crown, angled cheeks, narrow teal eye slit and restrained red brow mark.
- Reworked the cuirass as paired sloped breastplates with articulated abdominal lames, matching rear/side coverage, and a compact teal skull plaque.
- Refined shoulder caps, shortened the front red lappets, retained a long dark-red rear cape, and redesigned the separate shield as a tapered heraldic shield with a matching skull crest.
- Preserved the original Elite 69-bone host rig and hand anchors; Elite sword/shield remain separate attachables with exact copied skeletons and existing animations.
- Retained 13 Advanced Test 05 assets byte-identically from the supplied baseline.

Static verification: 27 JSON files parsed; 6 geometries; 346 total geometry bones; 611 cubes; all 611 use explicit per-face UVs; zero UV bounds violations; duplicate geometry IDs absent; host client geometry/texture references, render controllers, animation identifiers, item/attachable IDs, equipment loot table, main/offhand flags, copied skeleton metadata and BP→RP manifest dependency all resolve. Outer MCADDON and nested MCPACK CRC tests passed.

**Test 13 is a design candidate, not user-approved and NOT runtime verified.** No Minecraft Bedrock launch was performed. The user's reported 42 warnings remain undiagnosed because the actual Content Log was not provided. Do not claim they are fixed.


## 3I. Approved Elite Bone Guard Cult Knight — full progression integration Test 14

**The Test 13 Cult Knight design is USER-APPROVED AND FROZEN (2026-12-14).** The exact approved design is a fully armoured silver-white manufactured-plate Bone Guard, dark blood-red rear cape and short front lappets, closed knightly helmet, and contrasting teal skull heraldry on chest and separate shield. Do not redesign, recolour, simplify, or reinterpret it unless the user explicitly requests that.

**Test 14** promotes that approved Test 13 body, texture and separate sword/shield attachable meshes into the full five-entity Bone Guard progression package. It starts from the exact P11 source package saved in the user's Library, whose manifest versions were [1,0,10]. The new P11-derived package retains the same BP/RP UUIDs and advances header/module/dependency versions to [1,0,11].

- Full package entity roster remains: Standard Bone Guard, Advanced Bone Guard, Elite Bone Guard, Dread Bastion, and Dread Executioner.
- Production Elite entity ID remains `gravebound:bone_guard_elite_preview`; production Elite equipment IDs remain `gravebound:bone_guard_elite_sword` and `gravebound:bone_guard_elite_shield`.
- Elite retains the exact P11 69-bone skeleton metadata and hand anchors: rightItem [5.32, 10.633000000000001, -0.22000000000000003], leftItem [-5.5440000000000005, 11.01275, -0.6050000000000001].
- The separate Elite sword and shield attachables each have 70 bones (mesh-first + exact copied 69-bone host skeleton), parented to rightItem / leftItem.
- Test 06 sword flourish and shield brace animation assets are included and connected to the production Elite client entity / sword attachable.
- Standard, Advanced, Dread Bastion and Dread Executioner assets are byte-identical to the P11 source baseline.
- Static checks: 55 JSON files; 14 geometry files; five BP/client entity matches; nine attachable/item chains; animation references; exact rig/copy skeleton; UV bounds; finite dimensions; parent graph; manifest dependency/version; final nested archive CRC. Zero static audit errors.
- Exact delivery hashes and checks: `source/docs/ELITE_BONE_GUARD_CULT_KNIGHT_TEST_14.md`.

**TEST 14 IS STATICALLY VALIDATED ONLY — NOT RUNTIME VERIFIED.** The assistant did not launch Minecraft Bedrock. The earlier user-reported 42 Content Log warnings remain undiagnosed because the actual log was not supplied. Do not describe them as resolved. The exact integrated Test 14 package must be tested in Bedrock, and its actual Content Log inspected, before claiming runtime success or warning-free behaviour.


## 8. Champion and Legendary magical identity / animation standard

- Champion and Legendary forms must each have their own distinctive magical visual identity and unique animation language. Do not settle for a generic particle aura, recolour, or reused humanoid animation.
- Legendary must exceed Champion in scale, layering, spectacle and animation uniqueness—not merely particle count or animation speed.
- **Ability-design timing:** design role-specific Champion / Legendary abilities as part of the complete undead evolution-tree profile. Do not prematurely invent isolated ability kits while only one model is being produced and the wider tree has not yet been profiled.
- Visual presentation work may proceed earlier: signature idle stance, weapon/shield presentation, ambient magical style, and foundational non-ability animations.
- Effects should be state-driven, readable and bounded for Android/mobile performance. Ambient effects remain restrained; event-specific effects are added only when their relevant gameplay/animation states are designed. Coloured texture pixels alone do not prove emissive rendering.
- Implement effects with geometry locators, particle resources, client-entity effects and animation/controller wiring appropriate to the target Bedrock version. Validate actual renderer/runtime behaviour; static JSON is not proof of visible emission.

## 8A. Dread Bastion Champion Path A — approved baseline / R12

- Preserve the approved R11 Armoured Warlord body exactly: obsidian / cold-gunmetal armour, restrained bronze, multi-spired helm, Warding Teal face channel and chest ward, broad pauldrons and split violet cloth.
- Corrected R12 uses the exact integrated full-progression v1.1 host geometry: 29 bones, 401 visible cubes, exact unchanged 512×512 atlas, 16 invisible locator maps. Removing only those locator maps makes its full geometry object equal to the source.
- Exact approved anchors: rightItem [7.55,11.25,-2.72], parent bastion_right_gauntlet; leftItem [-7.55,11.25,-2.72], parent bastion_left_gauntlet. A former leftItem Y=13.7 draft was wrong. Always compare against the exact source archive member.
- Measured locators: leftItem.shield_front_ward [-7.55,11.218,-8.24]; rightItem.maul_ground_contact [7.55,21.4695,-2.72].
- Maul and Great Bulwark Shield remain separate attachables. Maul: 28 cubes, 14.175×21.2895×6.1965 units; shield: 27 cubes, 11.904×14.8×5.968 units. Equipment_01 models, attachables and atlas match the integrated full-progression v1.1 source byte-for-byte.
- Champion presentation: near-motionless sentinel stance; shield presented as a defensive wall; maul head planted beside the Bastion while the gauntlet retains the haft; subtle Warding Teal pulse from the shield sigil over a faint close-fitting ward veil around the full silhouette.
- Showcase planted idle is separate from future active-entity held-weapon behaviour. The live entity carries the maul normally and must not walk with it planted.
- Static maul presentation prototype: maul_plant (1.55s), idle_bastion_planted, maul_lift and idle_weapon_ready. Preview-only controller plants once then holds. The exact outer head plane is local Y=10.2195; after 180° Z rotation around the rightItem pivot Y=11.25 it reaches Y=1.0305. The current -1.0305 attachment translation gives nominal Y=0 contact. This is static math, not Bedrock confirmation.
- Presentation pass 02 now includes a 3-degree shield wrist-settle / hold animation and two low-count particle definitions. A preview controller sequences shield/chest → eyes/pauldrons/helm → boots to create a shield-originating travelling ward pulse. This is a particle-glyph approximation of a close-fitting veil, not a continuous geometric forcefield or emissive shader.
- Champion abilities and combat moves are deferred until the entire Bone Guard evolution tree is profiled.
- Static JSON / geometry / equipment / animation-reference / particle-document / ZIP checks passed. The integrated preview .mcaddon was assembled from the full-progression source pack with matching BP/RP dependency version 1.0.1. Not Blockbench app-import verified and not Minecraft runtime verified.
- Current geometry SHA-256: 5a4e398c75ee09edc1c45b2de5a7355e4190e9ae42718c7eeb74d88571df95a3.
- Body / presentation ZIP SHA-256: a010ff96bea23007a712fdd1126c849f01be06177448e4db7bf7948c426c6b4b.
- Weapon presentation ZIP SHA-256: e8fc4a21c4f15e485a5f89eeb9ec9d979f47c8e5e370fe3540d73e03968697b2.
- Presentation pass 02 ZIP SHA-256: 132d562339bce9f08f2d0bc340638052423fb88133e551087a68fdf21efd773e. Integrated preview .mcaddon SHA-256: c8fcf02b8874ce26d33eef68487226c83201712d32fbd2fd2a98da94335656b0.\n- See source/docs/DREAD_BASTION_CHAMPION_R12_BODY_LOCATORS_AND_MAGIC_DESIGN.md and source/docs/DREAD_BASTION_R12_EQUIPMENT_AUDIT.md.


## Dread Bastion R12 presentation pass 03 — corrective build
- Keep three channels separate: approved built-in model glow, dedicated tiny shifting model-orb particles at eye/chest locators, and the shield's faint full-body veil. The veil uses an entity-AABB surface emitter; do not attach it only to selected armor/body locators or reuse model-orb particles for it.
- Pass 03 lowers the planted shield attachment (leftItem) by 1.25 model units as a conservative correction; body geometry and shield mesh remain unchanged. Runtime grip/facing still require screenshots.
- Bastion preview now has full melee knockback resistance and gravity/collision enabled. Do not call this runtime-confirmed until the user tests it in Bedrock.
- Define enchanted aliases on attachables using controller.render.item_default. Ensure Bone Guard attachables reference exact geometry identifiers and equipment geometry files are under models/entity/ so the client geometry loader discovers them.
- Pass 03 static checks pass; no Blockbench application import or Minecraft runtime test has been performed. See the Pass 03 README and hashes in the working artifact bundle.


## Dread Bastion R12 presentation pass 04
- User reported the Bastion spawned without his weapon. Pass 04 explicitly declares `minecraft:wearable` on the custom maul (`slot.weapon.mainhand`) and shield (`slot.weapon.offhand`), retaining `minecraft:hand_equipped` for the maul and offhand compatibility for the shield. This is a static item-slot configuration correction; actual spawn equipment still needs Bedrock runtime confirmation.
- Pass 04 adds a restrained one-shot cape settle during the initial planted-weapon setup, adds a subtle shield-sigil pulse at `shield_front_ward`, and slightly improves the sparse full-body AABB veil's readability. Model-orb effects remain separate from shield magic and built-in body glow.
- The approved Bastion body geometry, atlas and equipment meshes are byte-identical to pass 03. Static checks: 14 geometry identifiers indexed; all attachable/client geometry refs resolve; 7 animation definitions and controller/effect/locator refs resolve; JSON and ZIP CRC checks pass.
- Pass 04 MCADDON SHA-256: c587f7f160a3642dc6fb4ce82e1a776adb0a8403447985425421b6c7af450647. RP: 9d58f08481560433a5d1b3e7f0e44b4852cd82d774c7d9b9cac80550c27c436a. BP: e70c960f36b1898b3812f813cb60ace6b0a9f0f8adb541bb4e9075d819e8f658.
- Not Minecraft runtime tested; do not claim weapon equip, shield grip, animation or particle rendering confirmed.


## 8. Mandatory runtime-regression gate (added after Pass 04 failure)
- Treat the user's runtime Content Log and screenshots as authoritative evidence. A prior static pass or a prior release-note claim is not proof that the delivered archive contains the fix.
- For every attachable referencing `controller.render.item_default`, assert required material/texture aliases exist in that exact attachable. Never infer alias presence from a sibling attachable or render-controller file.
- Lint every particle Molang expression against the target Bedrock particle context/version. Do not assume variable case changes fix unknown-variable errors.
- Knockback resistance is gameplay behaviour: never set it to 1.0 merely to stop excessive launch if the preview is expected to move when hit. Test the intended response in Minecraft.
- Equipment transforms are runtime-dependent. Static AABB calculations are preliminary only; require front/side/rear in-game inspection, separate main/offhand assignment tests, and animated-arm follow tests before claiming correct placement.
- Compare attachables to the immutable user-confirmed Test 04 copied-host-skeleton / parented-item-bone implementation before modifying any Bone Guard attachment path.
- A release is not runtime-passed until the exact delivered archive is imported, the Content Log is checked, and the user confirms the relevant in-game behaviour. Record failures and reject the affected pass rather than masking them with another version number.
- See failure log entry 44 for the Pass 04 regression and concrete prevention checks.

## 9. Pass 04 recovery — exact source and proven attachment rules
- Treat Pass 04 as runtime-failed and rejected. Do not reuse its unverified equipment transforms or claim the previous static release gate caught its reported errors.
- The six production Bone Guard attachables that use `controller.render.item_default` must each define both `material.enchanted` and `texture.enchanted`, mapped to valid existing default resources where no separate glint resource is intended. Assert aliases in the exact final packaged files, not only staging files or sibling attachables.
- Bastion maul and shield must use the copied-host-skeleton / parented-item-bone method proven by the user-confirmed Test 04. Copy Bastion's own exact 29-bone hierarchy; add each equipment mesh bone first and parent it to its own correct anchor. Rebase every cube origin and per-cube pivot by the exact Bastion anchor. Do not substitute Bone Guard pivots or use the old single-root item-slot binding for this Bastion correction.
- Immutable runtime reference: Test 04 dual sword + shield and animated arm-following is USER-CONFIRMED WORKING IN MINECRAFT. Preserve its exact package. The assistant did not personally launch Minecraft; do not misstate this as assistant-run testing or static-only.
- Bastion anchors are rightItem [7.55,11.25,-2.72] parent bastion_right_gauntlet; leftItem [-7.55,11.25,-2.72] parent bastion_left_gauntlet. Copy exact source skeleton metadata; do not infer transforms from another entity.
- Restore the preview's expected movement. Do not set knockback resistance to 1.0. Keep gravity/collision enabled as intended, then test hit response in Bedrock.
- Particle Molang: remove optional random/lifetime variable expressions unless needed; if used, use only target-version documented particle-context variables. Case-only edits are not an acceptable validation. Parse/lint every expression and require a clean target-version Content Log.
- Equipment placement is not proven by AABBs. Rebase the maul/shield to the copied anchors; calibrate the planted maul animation and shield presentation from front/side/rear Minecraft screenshots. Do not stack guessed offsets.
- Before any future release, inspect the exact saved source archive, audit the final nested MCADDON bytes, assert aliases / copied skeleton / parent anchors / translated cube origins and pivots / slots / loot tables / physics / Molang / manifests / CRC, and clearly distinguish static checks from Blockbench import and Minecraft runtime.
- See failure log entry 45 for the full regression analysis and recovery checklist.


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


## 11. Dread Bastion R12 Presentation Pass 06 — animation refinement
- Pass 06 is an animation/controller-only refinement based on Pass 05; do not redesign the approved R11 body or change the R12 locator rig, body/equipment atlases, separate maul/shield meshes, item anchors, attachables, physics, or particle systems without a new user instruction.
- Maul plant/lift use 11 sampled smoothstep keyframes per channel. Original durations and exact endpoint transforms are preserved.
- Shield settle uses 7 sampled smoothstep keyframes per channel; endpoint transforms are preserved.
- Cape settle is a small damped two-stage movement ending neutral; it is one-shot, not a looping sway.
- Controller blends: 0.16s for intro transition and 0.10s for ward-cycle state transitions.
- Champion idle remains nearly motionless: no body bob, breathing, torso sway, foot shifts, or repeating limb motion.
- Bedrock keyframe interpolation is treated as linear; approximate easing through sampled keyframes, not unsupported/assumed spline modes.
- Static validation: 100 comprehensive recovery checks + 54 animation-specific checks passed, 0 failures. This is not Blockbench or Bedrock runtime verification.
- Pass 06 pack version [1,0,4]. Exact package/source checksums and animation files are recorded in `source/releases/dread_bastion_r12_pass_06/`.
- Runtime review is still required for maul planted contact, hand grip, shield facing, cape motion, controller blends, and Content Log cleanliness.


## 6A. Message conservation — mandatory collaboration rule
- The user has limited message attempts. Conserve them as a hard project constraint.
- Batch independent inspections, edits, validation, packaging, documentation and GitHub updates into one work cycle whenever practical.
- Do as much useful work as possible before replying; avoid progress-only messages, repeated explanations, redundant confirmations, unnecessary questions and asking the user to approve safe intermediate steps.
- Ask only when an essential user decision or runtime observation is genuinely required. If a runtime test is required, provide all relevant commands and checks together in one concise test request.
- Deliver one complete response with artifacts, checksums, exact validation status, limitations and the single next required user action. Never sacrifice accuracy or verification to appear fast.



## 12. Dread Executioner Halberd — Pass 10 attachment contract
- Do not reuse the Dread Bastion's copied-host-skeleton/parented-equipment architecture for the Executioner. The Executioner halberd uses the documented model-binding method because its item is in slot.weapon.mainhand and its host geometry has a rightItem bone.
- The Executioner halberd geometry must use format version 1.16.0 and a single weapon root with binding q.item_slot_to_bone_name(context.item_slot). Do not leave a root with neither binding nor parent; do not retain empty copied body bones in this binding-based geometry.
- Weapon cube origins and cube pivots are in item-local coordinates relative to frozen rightItem anchor [1.85,19.2,-3.72]. Preserve the approved 66-cube geometry, UVs, per-cube rotations, root rotation [0,0,-31.09731], texture and separate item/attachable chain unless explicitly instructed otherwise.
- Blood Omen locator offsets are already local to the weapon bone. NEVER subtract the entity rightItem anchor from locator offsets. Preserve all eight front/rear locators and verify their transformed world positions land on the blade.
- Frozen host anchors: rightItem [1.85,19.2,-3.72]; left hand [-1.95,12.9,-3.72]. Check the inverse root transform so the left hand lies on the shaft centreline. The item is attached by the main hand; the left-hand contact is geometric alignment only, not an independent engine constraint.
- Use oriented-box/SAT checks for diagonal weapon-vs-body clearance; broad AABB overlap can report false positives. Specifically check head, jaw and antlers. Still distinguish mathematical pose checks from Minecraft runtime rendering.
- Pass09 is superseded and must not be presented as a test candidate. Pass10 is structurally and mathematically checked, but Blockbench import and Minecraft runtime are still required before approval. Do not add flourish/attack animations until user approves the weapon.


## 2D. Primal Sovereign v63 Pass 05 — weapon-driven presence and host-rig blade magic

- Pass 04 was rejected after user-side Minecraft review: Greatblade looked idle, body motion was not substantially visible, and effects appeared glitchy/unrefined. Do not defend Pass 04 as visually successful.
- The copied-host-skeleton / parented-item-bone method is the user-confirmed successful Test 02–04 architecture. Preserve it. The Greatblade mesh root parents to rightItem at [7.7,18.3,-3.4]; keep the mesh separate and preserve the exact rebasing.
- Root cause in Pass 04's authored presentation: right upper arm peaked at 2.2°, right hand at 0.7°, and the weapon-specific animation only scaled the soul channel by 7.5%. Bone/emitter counts are not evidence of visible animation or effect quality.
- Pass 05 adds a 2.4-second one-shot reveal transitioning to a 5.2-second presence loop. The reveal drives the host right shoulder/upper-arm/forearm/hand chain; the separate Greatblade should follow through the proven copied skeleton. This is presentation only, not a gameplay attack or damage event.
- Pass 05 adds three non-rendering host rightItem locators for blade guard/soulflow/tip particles. Blade particle emission is driven by the host client entity/controller, not the attachable. Keep the three locator offsets tied to the exact rightItem pivot and the weapon mesh's corresponding locator positions.
- Preserve all 262 body cubes, 762 weapon cubes, body/weapon pivots, UVs, original body/weapon textures and right-hand-only carry. The body geometry may contain only the three explicitly documented locator metadata additions; do not alter visible geometry or force a two-handed grip.
- Pass 05 static audit: 40 checks passed, 0 failures. This does NOT prove Blockbench GUI import or Minecraft runtime. User-side Android Bedrock review is required for reveal playback, visible idle, actual Greatblade follow-through, particle placement/readability, clipping, Content Log and performance.
- Pass 05 package version [1,0,4]. Keep the complete source ZIP, MCADDON, separate BP/RP MCPACKs and detached SHA256SUMS together. Do not label Pass 05 runtime-approved until the user confirms the exact package in game.
