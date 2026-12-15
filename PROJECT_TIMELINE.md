# Gravebound — Project Timeline, File Index and Forward Plan
Last consolidated: 2026-12-15
Repository: https://github.com/hero1230X/Gravebound-Rise-of-the-Necromancer

> **READ THIS FIRST BEFORE CONTINUING ANY PROJECT WORK.** This is the single chronological source of truth for recent work, the current active task, completed/approved work, rejected experiments, and next steps. Do not choose a workstream by looking at whichever old technical document happens to be open. Follow the **Current active work** section.

## 1. Current active work — Dread Executioner animations

**Active workstream: Dread Executioner — Blood Omen animation and presentation.**
The user explicitly corrected the previous mistaken switch to Dread Bastion. Do not work on Bastion unless the user explicitly redirects.

### Baseline to preserve
- Entity: `gravebound:dread_executioner_champion_preview`.
- Frozen Concept 30 body and atlas.
- Separate Dread Executioner Halberd attachable; 44 visible cubes, approved UVs/texture, dynamic item-slot binding, two-hand grip arrangement and approved diagonal Z rotation `-31.09731°`.
- Blood Omen palette: Executioner Crimson `#681D2B`, Blood Red `#A93643`, Pale Bloodlight `#E18A83`, Blackened Garnet `#21171D`.
- Pass 03's stable presentation controllers, eight front/rear head locators and bounded weapon/body particles.
- Existing 2.8-second cloth-only idle; only four cloth/mantle bones are animated.

### Source-review milestone completed (2026-12-15)
- Read `AGENTS.md`, the assistant failure log and Pass 01–03 release notes/audits/controllers.
- Retrieved and inspected the Pass 03 source ZIP from the Library; SHA-256 `c337c31b7ff54219aad156122975bda6d1c8b021b1a3d6601bc6f7e20706cf28`.
- Inspected the frozen Concept 30 geometry: 32 bones, 410 cubes; the Pass 03 body geometry matches the archived Concept 30 geometry exactly at parsed-object level.
- Confirmed the only authored body animation is the 2.8-second cloth-only idle. No flourish, overhead execution or attack trail exists in Pass 03.
- Recovered the user's animation direction: intimidating idle, halberd flourish and heavy overhead execution.
- Recorded the two-hand grip rig anchors and constraints in `source/docs/DREAD_EXECUTIONER_ANIMATION_PLAN.md`.

### Animation milestone A completed — Pass 04 (static only)
- Added a separate 2.8-second intimidating idle layer with restrained torso breathing, neck counter-motion and a lowered, watchful head angle.
- Kept the original cloth idle unchanged and run both through the existing stable presentation controller.
- Kept both arms/hands and the halberd static in the approved ready grip; no geometry, texture, UV, pivot, attachable, locator or particle changes.
- BP/RP versions and dependency advanced together to 1.0.13.
- 58 production JSON files parsed; 32-bone / 410-cube body and 44-cube halberd preserved; all new animation bones resolve; archive CRC and nested-pack byte equality passed.
- Package hashes are in `source/releases/dread_executioner_animation_pass_04/SHA256SUMS.txt` and delivered artifact set.
- Blockbench import and Minecraft runtime are NOT tested. Pass 04 is an animation implementation checkpoint, not visual approval.

### Exact current state and next action
**Next: user runtime review of Pass 04's intimidating idle** on Bedrock 1.26.70.x / Android. Confirm whether the head angle and breathing read as intimidating, remain subtle, and do not disturb the held halberd. Record any Content Log warnings. After this checkpoint, author the separate halberd flourish; then author the heavy overhead execution with the support hand tracking the haft. Defer the swing trail until the overhead attack path is established. Preserve the preview entity's non-combat behaviour; do not invent melee AI or damage logic.

The separate-halberd attachment and support-hand relationship must remain correct through all motion. The exact rig inventory and pivot coordinates are in `source/docs/DREAD_EXECUTIONER_ANIMATION_PLAN.md`. Validate static JSON, Blockbench import and Bedrock runtime as separate gates. Pass 03 itself has not been Blockbench-import or Minecraft-runtime verified.

## 2. Recent chronological timeline

### 2026-12-12 to 2026-12-14 — Bone Guard equipment and evolution work
- Established the separate sword/shield attachable method and user-confirmed tests: Test 02 mainhand sword, Test 03 offhand shield, Test 04 dual sword+shield with animated arm-following.
- Advanced Test 05 and Elite Test 06 were user-confirmed in the combined package; Elite sword flourish was explicitly confirmed.
- Test 07 redesign was rejected. Test 08 Legion Captain and Test 09 armour refinements were documented as distinct design work.
- Test 13 Cult Knight concept was approved/frozen: manufactured silver-white plate, dark blood-red cape/lappets, closed knight helm, teal skull chest heraldry, separate shield.
- Test 14 integrated Cult Knight into the five-entity progression package. Static checks passed; it is **not runtime verified**. The reported 42 Content Log warnings remain undiagnosed.

**File trail**
- `source/docs/SKELETON_PARENT_OFFHAND_SHIELD_TEST_03.md`
- `source/docs/SKELETON_PARENT_DUAL_ATTACHMENT_ANIMATION_TEST_04.md`
- `source/docs/SKELETON_PARENT_ADVANCED_DUAL_ATTACHMENT_TEST_05.md`
- `source/docs/SKELETON_PARENT_ELITE_DUAL_ATTACHMENT_FLIP_TEST_06.md`
- `source/docs/ELITE_BONE_GUARD_REMODEL_TEST_07.md`
- `source/docs/ELITE_BONE_GUARD_LEGION_CAPTAIN_TEST_08.md`
- `source/docs/ELITE_BONE_GUARD_CAPTAIN_TEST_09.md`
- `source/docs/ELITE_BONE_GUARD_CULT_KNIGHT_TEST_13.md`
- `source/docs/ELITE_BONE_GUARD_CULT_KNIGHT_TEST_14.md`

### 2026-12-15 — Dread Bastion R12 recovery and presentation passes
- Pass 04 was a runtime-failed/rejected regression. Recovery notes preserve the actual causes and prevention rules.
- Pass 05 archived source corrections, reproducible build/validation scripts, equipment geometry and static audit.
- Pass 06 refined animation curves/keyframes and controller blends while preserving the approved body and equipment.
- Pass 07 refined shield presentation and ward veil.
- Pass 08 fixed the particle emitter lifetime component identifier. User reported the Bastion looked good and confirmed installation; do not overstate that as proof of every edge case.
- Bastion remains a **separate, preserved workstream**, not the active task.

**File trail**
- `source/docs/DREAD_BASTION_CHAMPION_R12_BODY_LOCATORS_AND_MAGIC_DESIGN.md`
- `source/docs/DREAD_BASTION_R12_EQUIPMENT_AUDIT.md`
- `source/releases/dread_bastion_r12_pass_05/` — README, BP/RP source, compressed equipment geometry, particle files, build/package/restore/validation scripts, SHA256SUMS and static audit.
- `source/releases/dread_bastion_r12_pass_06/` — animation/controller source, refinement specification, README, source notes, SHA256SUMS and static audit.
- `source/releases/dread_bastion_r12_pass_07/` — change specification, patch script, README, source notes and static validation.
- `source/releases/dread_bastion_r12_pass_08/` — README, particle fix and static audit.

### 2026-12-15 — Dread Executioner Blood Omen presentation passes
- Pass 01 archived the separate-halberd presentation baseline and restrained 2.8-second cloth-only idle. Body/atlas were preserved; weapon remained separate.
- Pass 02 expanded Blood Omen body/weapon particles and locator-driven halberd-head presentation.
- Pass 03 stabilized the body and weapon controllers, expanded the halberd-head locator layout to eight front/rear anchors, bounded particle counts and preserved the approved geometry, angle, grip and idle.
- Pass 03 static validation: 58 production JSON files parsed; 34/34 assertions passed; archive CRCs passed; embedded BP/RP matched standalone packs byte-for-byte.
- Pass 03 was **not** Blockbench application-import or Minecraft-runtime verified. Its README explicitly defers the swing trail until an actual attack animation exists.

**File trail**
- `source/releases/dread_executioner_presentation_pass_01/` — README, static audit and idle animation.
- `source/releases/dread_executioner_blood_omen_pass_02/` — README, checksums, audit, controllers, attachable, locators and particles.
- `source/releases/dread_executioner_blood_omen_pass_03/` — README, checksums, audit, controllers, attachable aliases, eight-anchor locator source and Blood Omen edge particle.
- Start with the Pass 03 README and audit, then compare Pass 01/02 animation/controller files. Do not assume a later attack animation exists simply because a presentation pass exists.

### 2026-12-15 — Repository documentation consolidation
- Created `PROJECT_MASTER_RECORD.md` as the consolidated project design, technical history, decision and verification ledger.
- Updated root `README.md` and `PROJECT_PROGRESS_2026-12-15.md` to point to the master record.
- Added explicit current-workstream routing. This is now superseded by this timeline so there is one authoritative chronological source rather than multiple competing pointers.

## 3. Current status by workstream

| Workstream | Latest recorded state | What is next |
|---|---|---|
| **Dread Executioner** | Pass 03 Blood Omen baseline; static checks passed; not Blockbench/runtime verified | **Active:** inspect existing animation files and define/author next Executioner animation; connect it correctly; consider swing trail only after attack animation exists |
| Dread Bastion | R12 Pass 08; separate approved maul/shield Champion; user-reported installation/visual acceptance | Leave untouched unless user reopens it or a specific runtime issue is raised |
| Bone Guard | Tests 02–06 user-confirmed; Cult Knight Test 13 approved; Test 14 statically integrated | Android runtime test Test 14 and diagnose actual 42-warning Content Log |
| Core RPG systems | Architecture and implementation history recorded in master record | Audit feature-by-feature; distinguish design, source implementation and runtime acceptance |
| Source archive | Root v2.42.14 ZIP predates changelog history through v2.42.19 and later specialist work | Create a clearly versioned complete current source snapshot; preserve the historical v2.42.14 archive |

## 4. Forward plan — ordered and gated

1. **Executioner animation source review (active, first).** Read Pass 01–03 animation/controller/attachable files and the failure log. Identify exact current animation inventory, missing state and rig constraints.
2. **Executioner animation implementation.** Author the next user-directed animation on the existing frozen Concept 30 skeleton. Keep the halberd separate and correctly attached. Do not modify the body or approved weapon mesh/angle to compensate for animation mistakes.
3. **Animation integration and static audit.** Connect animation/controller/attachable references, validate identifiers, bones, keyframes, Molang, manifests, package structure and checksums.
4. **Swing trail (deferred).** Add only after a real attack animation exists and its timing/weapon motion are established.
5. **Executioner visual/runtime gates.** Blockbench import, Bedrock 1.26.70.x runtime, Android review, both-hand grip, head locators, particles and Content Log. Record user-confirmed results separately from assistant static checks.
6. **Bone Guard Test 14 runtime follow-up.** Obtain the actual log and diagnose warnings rather than assuming they are harmless.
7. **Source archive reconciliation.** Build a versioned full source snapshot incorporating later tracked changes and specialist release source. Do not overwrite the historical v2.42.14 archive.
8. **Core RPG implementation/acceptance.** Continue the master record's pillar-by-pillar audit: persistent undead progression, eight soul lineages, mutations/resonance, 24 archetypes, five evolution stages, squads/War Table, spells/Grimoire, rituals, Graveworks, crypts, ranks, Lichdom and mobile UI.

## 5. Non-negotiable continuity rules

- “Start” or “continue” means continue the active **Dread Executioner animation** task unless the user explicitly names another workstream.
- Never jump to Dread Bastion because its technical notes appear in the repository or because a previous assistant confused the names.
- Never change frozen/approved geometry, texture, palette, proportions, weapon attachment architecture or user-confirmed models without explicit instruction or a demonstrated fault requiring a targeted fix.
- Never treat an old pass, changelog or design proposal as the current task. Use this timeline's active-work section.
- Preserve history: rejected experiments stay labelled rejected; completed passes remain archived; do not delete valid technical evidence just because it is not the active task.
- Read `AGENTS.md` and `source/docs/ASSISTANT_FAILURE_LOG_AND_PREVENTION.md` before modifying assets.
- Separate static validation, Blockbench import and Minecraft runtime testing. Never claim one gate proves another.
- Every build delivery includes complete editable source ZIP, MCADDON, separate BP/RP MCPACKs when applicable, README/install notes, SHA-256 checksums and an honest audit/verification statement.
- GitHub is the source of truth for editable source and documentation. Fetch current blob SHA before editing existing files; verify commits by fetching changed files again. Do not claim binary release assets are on GitHub unless actually uploaded.

## 6. Repository guide / authoritative documents

- **This file:** `PROJECT_TIMELINE.md` — chronology, active task, file map and next actions.
- `PROJECT_MASTER_RECORD.md` — complete project vision, locked decisions, roster, technical history and system status.
- `AGENTS.md` — mandatory engineering and delivery instructions.
- `source/docs/ASSISTANT_FAILURE_LOG_AND_PREVENTION.md` — regression history and prevention rules.
- `source/RELEASE_GATE.md` and `source/BUILD_INSTRUCTIONS.md` — release/build requirements.
- `source/CHANGELOG_v2.42.0.md` through `source/CHANGELOG_v2.42.19.md` (only versions present in repository) — historical base-project changes.
- `PROJECT_PROGRESS_2026-12-15.md` — short snapshot; defer to this timeline and the master record for details.

**When records appear to disagree, use this priority:** latest explicit user instruction → this timeline's Current active work → relevant latest release README/audit → master record → older changelogs and historical experiment notes.


### 2026-12-15 — Dread Executioner Pass 05: halberd hand-anchor repair (static only)
- User reported the Pass 04 halberd rendered underground. Exact Pass 04 archive inspection found a single `root` geometry bone with `q.item_slot_to_bone_name(context.item_slot)` binding and no copied host skeleton. The exact Executioner host has 32 bones; `rightItem` is parented to `dread_right_hand` at `[1.85,19.2,-3.72]`. The weapon mesh is authored around local origin, so a failed custom-entity binding leaves its long shaft around the entity/world origin and below terrain.
- Pass 05 replaces that binding with the user-confirmed Test 02–04 copied-skeleton method: mesh-first 44-cube halberd bone parented to `rightItem`, exact 32-bone Executioner skeleton appended, exact anchor pivot and full cube-origin/per-cube-pivot rebasing. Approved `-31.09731°` weapon rotation, cube dimensions/UVs/rotations, weapon texture, body, atlas, equipment IDs and particle/animation systems preserved. Weapon locators retain local grip-relative offsets.
- BP/RP/dependency incremented together to 1.0.14. Static validation: production JSON parsed; copied skeleton 32 + mesh bone; parent references resolved/acyclic; 44 cubes; item chain and manifests checked; final nested archive CRC and BP/RP byte identity passed. Package hashes are in `source/releases/dread_executioner_animation_pass_05/SHA256SUMS.txt` and the delivered source ZIP.
- **Not Blockbench-import or Minecraft-runtime verified.** The user must test Pass 05 for right-hand placement, left-hand support, ground clearance, particle locator alignment, Content Log and Android performance. Do not proceed to flourish until attachment is accepted.


### 2026-12-15 — Dread Executioner Pass 06: user-approved crescent halberd redesign (static only)
- User reported Pass 05 attachment now appears in the hand, but the attacking head is obscured by/inside the chest or visually absent. User approved the sweeping crescent fantasy-halberd direction and requested a longer, more fantastical weapon with a natural two-hand hold.
- Pass 06 replaces only the separate halberd mesh and texture: 61-cube extended haft, large crescent blade, hooked tip, rear counter-spike, reinforced socket, dark forged steel, pale cutting edge, oxblood inlay and restrained violet rune details, with a dedicated lower grip aligned to the support hand.
- Frozen Executioner body/atlas, exact copied 32-bone host skeleton, mesh-first parented attachable, rightItem anchor [1.85,19.2,-3.72], weapon rotation [0,0,-31.09731], eight Blood Omen locators, equipment identifiers/chains and animation systems are preserved. BP/RP header/module/dependency versions synchronized to 1.0.15.
- Static JSON, geometry/skeleton/anchor/locator preservation, ZIP CRC, duplicate-entry, nested-pack byte identity and checksums passed. Packages/source ZIP delivered in chat. GitHub Pass 06 folder stores release docs/manifests/checksums only, not binary assets.
- NOT Blockbench-import or Minecraft-runtime tested. User must inspect front/side/rear blade clearance, natural two-hand grip, idle stability, ground clearance, Content Log and Android performance. Do not claim visual acceptance until user confirms.


### 2026-12-15 — Pass 06 user review: halberd blade depth and clearance revision required
- User reports the new crescent curve is visually good and the weapon is visible, but the blade lacks a substantial back/body and reads like a curved outline. The weapon also sits too close to the Executioner's head and clips/glitches with his face.
- Pass 06 is therefore NOT visually accepted. Do not proceed to flourish or overhead execution animation.
- Next revision must give the crescent head real three-dimensional blade mass: broad forged body, visible rear/back face, substantial thickness, defined spine and reinforced socket; preserve the approved crescent silhouette. Reposition the weapon/holding pose so the blade clears the face/head while keeping a believable two-hand grip. Inspect exact Pass 06 geometry, hand pivots and rendered views before changing transforms; do not guess offsets.
- Keep frozen Executioner body/armour/texture untouched. Preserve separate attachable architecture and validate front/side/rear views, support-hand contact, head clearance, ground clearance, idle stability, Content Log and Android runtime. Static validation is not visual/runtime acceptance.
- Documentation-only update: no source geometry, texture, package or checksum changed. Pass 06 artifacts remain unchanged.


### 2026-12-15 — Approved Legion Asset Collection staged in GitHub
- Added `source/releases/approved_legion_asset_collection/` containing actual copied Git blobs: six Standard/Advanced/Elite Bone Guard sword/shield attachable definitions; Dread Bastion Champion preview entity definition; Bastion maul and Bulwark Shield geometry; Bastion Pass 06 presentation animation and controller; and Pass 08 Warding Veil particle.
- Collection README explicitly marks this as a partial staging snapshot, not an installable add-on. Latest body geometry/textures for all five models are not yet individually assembled in this folder; Bone Guard attachable definitions alone do not supply their referenced geometry. Executioner attack animations are intentionally absent because they have not been authored and weapon visual acceptance is pending.
- GitHub commit: `66467ce53308d55f6aa4c76e44c95739247252ec` (asset tree) followed by `aae6482074f8d35b4e2e14bc5b9d1e3c60a555a8` (collection README). Actual copied files were fetched back and their blob identities matched their source release blobs. This is source staging only, not a complete MCADDON or runtime-verified build.


### 2026-12-15 — Consolidated approved-legion source audit and build gate
- Began the actual Standard → Advanced → Elite → Dread Bastion Champion consolidation in source/releases/approved_legion_asset_collection/.
- Added CONSOLIDATION_STATUS.json and MODEL_SOURCE_MATRIX.md; revised README with exact included files, missing authoritative sources and validation gates.
- Inspected candidate crypt_guardian_champion_bastion geometry (11 bones, 68 cubes) and confirmed it is NOT the approved Dread Bastion R12 body (29 bones, 401 visible cubes). It was deliberately not substituted.
- The workspace currently includes the previously staged six Bone Guard equipment attachable definitions and Bastion preview entity, maul/shield geometry, Pass 06 presentation animation/controller and Pass 08 ward particle. The authoritative Bone Guard bodies/textures/equipment geometry and Bastion R12 body/texture are not present in the tracked GitHub source tree. Therefore no installable consolidated MCADDON was fabricated. Executioner remains excluded pending halberd correction; its attack animations are not authored.
- This milestone is a source audit and staging update, not pack integration or runtime validation. Next hard dependency: recover/add the exact approved source geometry and texture files, then integrate manifests/dependencies and validate the complete packs.


### 2026-12-15 — Deep source reconciliation for approved legion consolidation
- Corrected the earlier claim that Bastion authoritative source was unavailable: the Library contains the approved R11 body geometry and 512×512 atlas under `/Gravebound/Dread Bastion/Approved/`, plus the R11 source archive. The Equipment_01 folder contains maul/shield geometry, item/attachable definitions, equipment atlas and its source archive. R12 documentation confirms the 29-bone/401-cube body and 16-locator-only extension; stripping locator maps reproduces the R11 body exactly.
- Bone Guard Library folder `/Gravebound/Bone Guard Full Progression 01/` contains P01 v1.1 source ZIP and MCADDON. Test14 audit confirms the approved Elite Cult Knight integration was built from the exact P11 source archive and that Standard/Advanced/Bastion/Executioner assets were byte-identical to P11. However, the exact P11/Test14 source ZIP was not located in the inspected Library listings during this pass; P01 must not be substituted without byte-level comparison.
- Test14 Elite approval and animation scope documented: Cult Knight silver-white plate, blood-red cape/lappets, closed helm, teal skull heraldry; Elite Test06 sword flip/catch and shield-brace animation files included by Test14 audit. Static validation only; runtime not verified.
- Dread Executioner remains excluded from this milestone. Frozen Concept30/native Blockbench sources exist in Library; intimidating idle exists in Pass04/05; Pass06 halberd is rejected pending thicker rear blade body and face clearance. No attack animations authored.
- Updated collection README, MODEL_SOURCE_MATRIX and CONSOLIDATION_STATUS with exact Library source locations and recovery gates. No binary source extraction/reassembly or consolidated MCADDON build was performed in this turn. Workspace remains non-installable until exact current archives are recovered and merged.
