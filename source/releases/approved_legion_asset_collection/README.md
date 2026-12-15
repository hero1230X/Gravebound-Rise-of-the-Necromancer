# Approved Legion Asset Collection

This is the consolidation workspace for Bone Guard Standard → Advanced → Elite and Dread Bastion Champion. Dread Executioner is excluded from this milestone, even though the source archive includes its preview assets; no Executioner attack animations are included.

## Newly recovered Test14 source
The exact user-uploaded archive `Gravebound_Bone_Guard_Full_Progression_12_Cult_Knight_Test_14_Source.zip` was extracted on `automation/import-test14-source` and PR #56 was merged into `main` at `03871f1647e58855f33113146d9819a8e8b843b1`. The recovered source is now in `source/imports/test14/`.

Extracted tree: `source/imports/test14/`. It contains BP/RP source, five preview entity definitions, 14 geometries, nine attachables, textures, item/loot definitions, render controllers, and Elite Test06 sword flip/catch and shield-brace animation assets. The Test14 audit reports 55 JSON parses and archive CRC pass; it is static-only and not runtime verified. The previously reported 42 Content Log warnings remain undiagnosed.

## Canonical sources and reconciliation rules
- Bone Guard current source: Test14 extracted archive, based on P11. Its audit says Standard, Advanced, Bastion and Executioner assets are byte-identical to P11. This corrects the earlier record that the archive was not located.
- Dread Bastion: use the approved R12 Pass 08 source for current Champion body locators, equipment and presentation. Do not assume the P11 Bastion copy in Test14 equals R12; compare before integration.
- The Library's P01 v1.1 archive is an early baseline and must not replace P11/Test14.
- Dread Executioner frozen Concept30/native Blockbench source remains excluded; Pass06 halberd needs a solid rear blade body and face clearance.

## Existing staging
The earlier staged collection includes six Bone Guard attachable definitions and Bastion preview/equipment/presentation fragments. The extracted Test14 source is now on `main` under `source/imports/test14/`.

## Status
**Not an installable add-on yet.** Test14 source is merged to `main`, but no unified four-model pack or complete source ZIP has been built. Next: reconcile Test14 Standard/Advanced/Elite with R12 Bastion sources, assemble BP/RP and dependencies, audit all references, then package and checksum. Runtime verification remains outstanding.

See `MODEL_SOURCE_MATRIX.md` and `CONSOLIDATION_STATUS.json`.


## 2026-12-15 source reconciliation checkpoint
The approved R11 Bastion source archive, Equipment_01 source archive, 512x512 body atlas and body-with-item-anchors geometry were recovered from Library and inspected. The body-with-item-anchors geometry parses to 29 bones / 401 cubes and is exactly equal to the Bastion geometry in the R11 source archive. The separate R12 locator audit defines 16 invisible locator maps and confirms the approved R12 extension. The inspected body-with-item-anchors file itself does not contain those locator maps. The R12 Pass08 binary pack/source archive is not stored in the GitHub text-only release folder; its exact locators, copied-skeleton equipment, presentation animation/controller and particle hotfix still need to be assembled from source inputs before pack integration.


## R12 body reconstruction checkpoint
The 16 invisible locator maps have been applied locally to the approved 29-bone / 401-cube Bastion body. The resulting file's SHA-256 exactly matches the R12 Locator Audit expected value `5a4e398c75ee09edc1c45b2de5a7355e4190e9ae42718c7eeb74d88571df95a3`; stripping locators reproduces the approved R11 geometry. See `R12_BODY_RECONSTRUCTION_AUDIT.json`. The geometry is not yet integrated into a consolidated pack. Pass05 equipment, Pass06/07 presentation and Pass08 particle sources are located in GitHub and remain to be applied.
