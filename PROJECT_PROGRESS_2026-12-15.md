# Gravebound — Project Progress Snapshot
Updated: 2026-12-15

**Canonical detailed record:** [PROJECT_MASTER_RECORD.md](PROJECT_MASTER_RECORD.md). This snapshot is intentionally concise; the master record contains the consolidated project vision, locked decisions, species/roster history, technical milestones, build status, verification boundaries and open-work checklist.

## Current project direction
Gravebound is a dark-fantasy necromancy RPG add-on for Minecraft Bedrock 1.26.70.x, developed for Android-first use. Core pillars include persistent individual undead progression, eight soul lineages, mutations/resonance, a 24-archetype legion, five evolution stages, tactical squads/War Table, spells/Grimoire, four ritual tiers, five Graveworks, crypt exploration, seven Necromancer ranks and Lichdom.

## Locked architecture and art direction
- Evolution: Standard → Advanced → Elite → Champion → Legendary; creature tier is independent of Necromancer rank.
- Champion evolution requires complete previews and a permanent player-selected doctrine; Bone Guard begins as balanced general-purpose frontline infantry.
- Two persistent mutation slots; lower tiers remain strategically relevant; species-specific evolution, not recolours.
- Overall visual identity: The Abyssal Legion — cold grey-white bone, near-black obsidian, dark violet cloth, cold gunmetal and deliberate lineage-specific arcane colours.
- Preserve approved/frozen models and user-confirmed checkpoints.

## Current creature work
- **Bone Guard:** copied-host-skeleton / parented-item-bone attachment method is user-confirmed through Test 04 dual sword+shield with animated arm-following. Advanced Test 05 and Elite Test 06 were also user-confirmed in the combined package. Test 13 Cult Knight design is approved/frozen; Test 14 integrates it into the five-entity progression package and is statically validated but NOT runtime verified. The reported 42 Content Log warnings remain undiagnosed.
- **Dread Bastion:** approved R11 Armoured Warlord body/R12 locator rig, separate Great Bulwark Shield and Bastion Maul, Warding Teal presentation. Pass 08 corrected the particle emitter identifier. User reported the Bastion looked great and confirmed installation; do not infer every technical edge case was tested.
- **Dread Executioner:** frozen Concept 30 body, separate diagonal two-handed halberd, Blood Omen crimson presentation. Pass 03 is the latest package: stable controllers, eight paired front/rear blade locators, body aura and bounded weapon particles. Static validation: 58 production JSON files, 34/34 assertions, archive CRC and embedded-pack byte checks passed. NOT Blockbench-import or Minecraft-runtime verified.
- **Low-tier remodels:** the first v2.42.14 Skeletal Thrall / Crypt Stalker / Crypt Guardian batch is explicitly superseded/rejected. The master record documents the intended redesign targets. Skeletal Thrall Gravebound Warden proposal is not yet approved.

## Repository and release status
- Root README now links to the master project record, contributor instructions, build instructions, release gate and failure log.
- The top-level source archive is named v2.42.14; tracked changelog history reaches v2.42.19 and separate later specialist work. Do not describe the top-level ZIP as the complete latest source snapshot.
- Specialist binary packages/source ZIPs are not assumed to be stored as GitHub release assets. See each release folder and its SHA/audit record.
- Always deliver complete editable source ZIP, MCADDON, separate BP/RP packs when applicable, README, checksums and audit for each build.

## Verification discipline
Static JSON/geometry/reference/ZIP checks, Blockbench application import and Minecraft Android runtime acceptance are separate gates. Record exact Bedrock version, device, Content Log and observed behaviour. Never claim runtime success from static validation alone.

For full specifications, history, exact IDs/anchors/hashes, known risks and next actions, use [the Master Project Record](PROJECT_MASTER_RECORD.md).

## Current task pointer (2026-12-15)
Read [PROJECT_TIMELINE.md](PROJECT_TIMELINE.md) before continuing. Active workstream: **Dread Executioner animation development**. Pass 04 intimidating idle is implemented and statically validated; Blockbench/runtime not tested. Next: user review of idle in Bedrock, then halberd flourish and heavy overhead execution. See [DREAD_EXECUTIONER_ANIMATION_PLAN.md](source/docs/DREAD_EXECUTIONER_ANIMATION_PLAN.md) and [Pass 04 release](source/releases/dread_executioner_animation_pass_04/). Preserve frozen Concept 30 and the separate two-hand halberd.

## Current task pointer — 2026-12-15 update
Pass 04's intimidating idle remains implemented, but its halberd attachment failed in the user's runtime test (weapon underground). Pass 05 repairs the attachment using the exact Executioner 32-bone copied skeleton and `rightItem` anchor `[1.85,19.2,-3.72]`, with mesh-first parenting and exact cube-origin/pivot rebasing. BP/RP/dependency are 1.0.14. Static validation passed; Blockbench import and Minecraft runtime are NOT verified. Test Pass 05 before proceeding to flourish. User message conservation is mandatory: batch work and avoid redundant messages/questions.


## Current task pointer — 2026-12-15 Pass 06
The user reported Pass 05's halberd now appears in the hand, but the head is obscured by/inside the chest or seems absent. User approved a longer fantasy crescent halberd. Pass 06 replaces only the separate weapon mesh/texture; frozen Executioner body, copied host skeleton, rightItem anchor, weapon orientation, locators and equipment chain are preserved. Static validation passed; Blockbench import and Minecraft runtime are NOT verified. Next action: user imports Pass 06 and checks front/side/rear blade clearance and natural right-hand/left-hand grip, plus Content Log. Do not proceed to flourish until weapon presentation is accepted.


## Latest Pass 06 user feedback — correction queued
The user likes the crescent curve and confirms the weapon is visible, but reports the blade lacks a substantial back/body and looks like a curved outline; it also sits too close to the Executioner's head and glitches with his face. Pass 06 is not visually accepted. Next: inspect exact weapon geometry and host anchors; add a solid thick blade body with a visible rear face/spine while preserving the approved crescent silhouette; adjust placement for face clearance and a natural two-hand hold. Frozen body stays untouched. No new build was produced for this feedback update; Pass 06 remains unchanged. Do not proceed to attack animations before visual acceptance.


## GitHub asset staging milestone
Created `source/releases/approved_legion_asset_collection/` with actual reusable source assets: Bone Guard Standard/Advanced/Elite sword/shield attachable definitions, Dread Bastion preview entity definition, Bastion maul and shield geometry, Bastion presentation animation/controller, and ward particle. The files are copied from existing Git blobs and key paths were fetched back successfully. This is a partial staging collection, not a complete add-on: full approved body geometry/textures and referenced Bone Guard equipment geometries still need to be assembled. Executioner animations are intentionally not included because they are not authored and the weapon is still under visual revision.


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
