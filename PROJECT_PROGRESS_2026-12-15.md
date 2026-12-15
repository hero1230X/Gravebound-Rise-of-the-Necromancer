# Project Progress Snapshot — 2026-12-15

## Current active task
Approved Legion source consolidation: Bone Guard Standard → Advanced → Elite → Dread Bastion Champion. Dread Executioner is excluded from this milestone.

## Latest milestone — Test14 archive recovered
The user uploaded `Gravebound_Bone_Guard_Full_Progression_12_Cult_Knight_Test_14_Source.zip` to the GitHub repository root because direct chat upload was blocked. GitHub Actions successfully extracted it to branch `automation/import-test14-source`, commit `83917e144c33882beb92f971a75c5fe656980827`. PR #56 merged to `main` at `03871f1647e58855f33113146d9819a8e8b843b1`.

The extracted tree contains 87 entries (65 changed files / 142,703 additions), including five preview entities, 14 geometries, nine attachables, BP/RP manifests, items, loot tables, textures, render controllers and the Elite Test06 sword flip/catch and shield-brace animations. The Test14 audit reports 55 JSON files parsed, geometry/entity/attachable checks and nested pack CRC passing. This is static validation only, not Minecraft runtime validation. The reported 42 Content Log warnings remain unresolved.

Earlier timeline notes saying the P11/Test14 ZIP was not found are superseded by this recovery. Do not ask the user to upload it again. Keep Dread Executioner excluded despite its assets being present in the source archive. For Dread Bastion, reconcile against the approved R12 Pass 08 source; Test14 only confirms byte identity to P11 and does not prove P11 equals R12.

## Consolidation status
- Test14 source merged to `main`; exact approved Dread Bastion R12 Pass08 source recovered from Library.
- Approved Legion 1.0.12 is built: MCADDON, standalone BP/RP MCPACKs, complete editable source ZIP, README and SHA-256 manifest.
- Static validation passed: 52 production JSON files and 21,257 checks; zero failures.
- Next: user-side Android Bedrock runtime test and actual Content Log inspection; the reported 42 warnings remain undiagnosed.

## Latest consolidation milestone — 2026-12-15
- Merged the recovered Test14 source into `main` (PR #56; merge commit `03871f1647e58855f33113146d9819a8e8b843b1`).
- Correction: Bastion R12 Pass08 was already completed and approved before work moved to Dread Executioner. Its body, separate equipment, animations/controllers, Warding Veil and particle hotfix are frozen; do not rebuild or reapply these passes.
- The extra locator-hash reconstruction was redundant cross-checking only and is not a new model-development requirement. At the time of this checkpoint, the remaining work was integrating the finished R12 Bastion assets with Bone Guard Standard/Advanced/Elite from Test14 and packaging the four-model add-on. That work is completed in the later Approved Legion 1.0.12 milestone below.

## Verification discipline
Static JSON/geometry/reference/ZIP checks, Blockbench import and Minecraft Android runtime acceptance are separate gates. Do not claim runtime success from static validation.

For chronology, detailed decisions and routing, use [PROJECT_TIMELINE.md](PROJECT_TIMELINE.md). For full design/technical history, use [PROJECT_MASTER_RECORD.md](PROJECT_MASTER_RECORD.md).


## Latest milestone — Approved Legion 1.0.12 built (2026-12-15)
- Recovered the actual R12 Pass08 source ZIP from Library; the earlier “source inaccessible” conclusion was wrong. Source SHA-256: `e4a666042c0a23bd728fda2a86acace74fd75260e996ce63b86820fa9fa68a4d`. Test14 source ZIP SHA-256: `65717c92e3a27d1ba6845ef75e7d1ebc7c1631278aae8cbee51aa0e62fe3219b`.
- Consolidated Standard, Advanced, Elite Cult Knight and frozen Dread Bastion R12 Pass08. Executioner excluded.
- 21 Bastion production assets copied byte-identically from Pass08; R12 body and atlas hashes match approved values.
- 52 JSON files parsed; 25 integration assertions plus 21,232 deep geometry/UV/atlas/preservation assertions passed; zero failures. BP/RP manifests and dependency synchronized at 1.0.12; outer/nested archives verified.
- Deliverables and SHA-256 values are recorded in the collection release folder. Minecraft runtime and Blockbench import remain untested; 42 reported Content Log warnings remain undiagnosed.


## Latest active work — Dread Executioner Halberd Pass 07 (2026-12-15)
- Recovered exact Pass06 source ZIP from Library; retained Pass06 as immutable baseline.
- Built weapon-only Pass07 candidate: crescent arc repositioned outboard/down, reinforced throat bridge, four backing plates; 66 weapon cubes. Frozen body/atlas, host rig, rightItem/hand anchors, root rotation, eight Blood Omen locators and equipment/effect/animation references preserved.
- BP/RP synchronized at 1.0.16. 58 JSON files parse; UV, frozen body texture hash, ZIP CRC and embedded pack identity checks pass.
- Delivered MCADDON, BP/RP MCPACKs, full editable source ZIP, README, static audit and offline front/side/rear projections. See `source/releases/dread_executioner_halberd_pass_07/`.
- NOT TESTED: Blockbench app import, Minecraft/Android runtime, grip/clearance, Content Log. Executioner weapon is still a review candidate; do not begin flourish/attack animations until user approval.


## Latest active work — Dread Executioner Halberd Pass 08 (2026-12-15)
- Pass07 rejected: crescent still crowds face. Root cause addressed as depth placement, not mesh silhouette.
- Pass08 moves the whole separate halberd bone 2.28 units forward (negative Z), pivot `[1.85,19.2,-3.72]` → `[1.85,19.2,-6.0]`; preserves mesh (66 cubes), XY grip alignment, root rotation, body/atlas, host rig, locators and equipment chain. BP/RP 1.0.17.
- Static JSON, ZIP CRC, embedded pack identity and SHA-256 checks pass. Deliverables: MCADDON, BP/RP MCPACKs, editable source ZIP and checksums.
- Runtime clearance/grip NOT TESTED. Pass08 remains unapproved; wait for Android review before any animation work.


## Pass 08 recheck correction
- Recheck found initial BP dependency metadata mismatch (1.0.16 vs RP 1.0.17); corrected and rebuilt all Pass08 packages and source ZIP.
- 58 production JSON files parse; archive CRCs and embedded-pack identity pass; BP/RP header/module/dependency versions synchronized at 1.0.17; all checksums verify. Runtime appearance remains untested.


## Latest active work — Dread Executioner Halberd Pass 09 (2026-12-15)
- Pass08 failed in-game. Deep source review found the attachable geometry was expressed in entity-space rather than item-local coordinates; pivot-only Z adjustment did not create the intended translation.
- Pass09 localizes all 66 cube origins, cube pivots present and eight Blood Omen locator offsets against frozen rightItem anchor [1.85,19.2,-3.72]. Root bone [0,0,0], no external parent; rotation unchanged.
- Preserves weapon design, dimensions, UVs, rotations, texture, body geometry/atlas, item/effect architecture. BP/RP synchronized at 1.0.18.
- 58 JSON files parse; manifests/dependency match; ZIP CRC and embedded-pack identity pass; all package SHA-256 values verify. See source/releases/dread_executioner_halberd_pass_09/.
- Runtime/Blockbench import, face clearance, two-hand grip, particles and Android performance NOT TESTED. Wait for user review; no attack animation until approval.
