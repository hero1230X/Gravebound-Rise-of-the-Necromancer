# Approved Legion Asset Collection

This is the consolidation workspace for Bone Guard Standard → Advanced → Elite and Dread Bastion Champion. Dread Executioner is excluded from this milestone, even though the source archive includes its preview assets; no Executioner attack animations are included.

## Newly recovered Test14 source
The exact user-uploaded archive `Gravebound_Bone_Guard_Full_Progression_12_Cult_Knight_Test_14_Source.zip` has been extracted into the GitHub branch `automation/import-test14-source` at commit `83917e144c33882beb92f971a75c5fe656980827`. PR #56 is open and unmerged: https://github.com/hero1230X/Gravebound-Rise-of-the-Necromancer/pull/56.

Extracted tree: `source/imports/test14/`. It contains BP/RP source, five preview entity definitions, 14 geometries, nine attachables, textures, item/loot definitions, render controllers, and Elite Test06 sword flip/catch and shield-brace animation assets. The Test14 audit reports 55 JSON parses and archive CRC pass; it is static-only and not runtime verified. The previously reported 42 Content Log warnings remain undiagnosed.

## Canonical sources and reconciliation rules
- Bone Guard current source: Test14 extracted archive, based on P11. Its audit says Standard, Advanced, Bastion and Executioner assets are byte-identical to P11. This corrects the earlier record that the archive was not located.
- Dread Bastion: use the approved R12 Pass 08 source for current Champion body locators, equipment and presentation. Do not assume the P11 Bastion copy in Test14 equals R12; compare before integration.
- The Library's P01 v1.1 archive is an early baseline and must not replace P11/Test14.
- Dread Executioner frozen Concept30/native Blockbench source remains excluded; Pass06 halberd needs a solid rear blade body and face clearance.

## Existing staging
The earlier staged collection includes six Bone Guard attachable definitions and Bastion preview/equipment/presentation fragments. The extracted Test14 source is available separately in the review branch until PR #56 is merged.

## Status
**Not an installable add-on yet.** PR #56 is open/unmerged; no unified four-model pack or complete source ZIP has been built. Next: reconcile Test14 Standard/Advanced/Elite with R12 Bastion sources, assemble BP/RP and dependencies, audit all references, then package and checksum. Runtime verification remains outstanding.

See `MODEL_SOURCE_MATRIX.md` and `CONSOLIDATION_STATUS.json`.
