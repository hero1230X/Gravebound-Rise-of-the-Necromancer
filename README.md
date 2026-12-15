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
