# Approved Legion Asset Collection — staging snapshot

This folder contains real, reusable source files copied from the repository's existing release blobs. It is a **partial source collection, not yet a complete installable add-on**.

## Included actual assets

- Standard, Advanced and Elite Bone Guard sword/shield attachable definitions (six JSON files).
- Dread Bastion Champion preview entity definition.
- Dread Bastion maul and Bulwark Shield geometry assets.
- Dread Bastion presentation animation and animation controller (Pass 06).
- Dread Bastion Warding Veil particle definition (Pass 08).

## Explicit exclusions / missing source assets

This snapshot does not pretend to contain complete body models or a ready-to-import pack. The current Git tree does not expose the latest Standard, Advanced, Elite, Dread Bastion and Dread Executioner body geometry/texture files as individually reusable source assets in the relevant progression release folders. The Bone Guard attachable definitions alone do not supply their referenced geometry. The Dread Executioner Champion body is frozen, but its current halberd presentation is still under correction; its attack animations have not been authored. No Executioner attack animations are included.

## Animation scope

The Dread Bastion presentation animation/controller are included. No Dread Executioner animation files are included in this collection. The Executioner remains pending weapon visual acceptance before animation work.

## Verification status

Files are copied by Git blob identity from their existing repository release assets; this does not constitute a new Bedrock pack build, dependency integration, Blockbench import, or Minecraft runtime test. Do not import this folder as an add-on. A complete consolidated add-on still requires the authoritative latest progression source package and the missing body geometry/texture assets to be assembled and audited together.


## Approved Legion model and animation asset staging
A partial collection of actual reusable model/equipment/animation source files is staged at [source/releases/approved_legion_asset_collection](source/releases/approved_legion_asset_collection/). It includes Bone Guard Standard/Advanced/Elite equipment attachable definitions and Dread Bastion geometry/effects/presentation animation assets. It is explicitly not yet a complete installable add-on; see its README for missing body geometry/textures and verification limits. Dread Executioner attack animations are not included because they have not been authored.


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


## Current project routing — 2026-12-15
The active task is the Approved Legion consolidation: Bone Guard Standard, Advanced, Elite and Dread Bastion Champion. Test14 source has been extracted to branch `automation/import-test14-source`; [PR #56](https://github.com/hero1230X/Gravebound-Rise-of-the-Necromancer/pull/56) is open and unmerged. The collection is not yet an installable add-on. See [PROJECT_TIMELINE.md](PROJECT_TIMELINE.md) for current routing and the latest source recovery milestone.
