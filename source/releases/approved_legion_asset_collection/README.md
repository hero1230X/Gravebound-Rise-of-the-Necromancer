# Approved Legion Asset Collection

This is the consolidation workspace for the six-model Approved Legion: Bone Guard Standard → Advanced → Elite, Dread Bastion Champion, Dread Executioner Champion with its separate two-handed halberd, and Primal Sovereign Legendary (the Executioner's upgraded form). Champion and Legendary are distinct models and both remain in the collection.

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
**Approved Legion 1.0.12 is built and statically validated.** It includes Bone Guard Standard, Advanced, Elite Cult Knight and the frozen Dread Bastion R12 Pass08. Dread Executioner is excluded. The MCADDON, standalone BP/RP MCPACKs, complete editable source ZIP, README and SHA-256 manifest were delivered in the ChatGPT conversation. Runtime verification remains outstanding.

See `MODEL_SOURCE_MATRIX.md` and `CONSOLIDATION_STATUS.json`.


## 2026-12-15 source reconciliation checkpoint
The approved R11 Bastion source archive, Equipment_01 source archive, 512x512 body atlas and body-with-item-anchors geometry were recovered from Library and inspected. The body-with-item-anchors geometry parses to 29 bones / 401 cubes and is exactly equal to the Bastion geometry in the R11 source archive. The separate R12 locator audit defines 16 invisible locator maps and confirms the approved R12 extension. The inspected body-with-item-anchors file itself does not contain those locator maps. The earlier statement that the R12 Pass08 binary source was unavailable was incorrect. The exact Pass08 source ZIP was recovered from Library and used as the authoritative Bastion source. Its production assets were integrated byte-for-byte; no Bastion rebuild or reapplication of passes occurred.


## R12 body reconstruction cross-check (redundant; not a development task)
A local locator-hash cross-check matched the expected R12 locator audit hash. This was performed unnecessarily during consolidation after the Bastion R12 Pass08 work was already complete. It is not a replacement for the approved R12 deliverable and does not create any requirement to rebuild or reapply Bastion passes. Preserve the frozen Pass08 model and equipment, animations/controllers, Warding Veil and particle correction unchanged.


## 2026-12-15 — Release 1.0.12 complete (static gate)
- Source inputs: exact Test14 archive and exact Dread Bastion R12 Pass08 source archive.
- Release scope: Bone Guard Standard, Advanced, Elite Cult Knight, Dread Bastion Champion. Dread Executioner excluded.
- Pass08 preservation: all 21 Bastion production assets byte-identical to source; body geometry and atlas hashes match approved values.
- Validation: 52 production JSON parsed; 21,257 static checks passed; zero failures; 12 geometry files; 4 entities/client entities; 8 items/attachables; 4 loot tables; all asset references resolved; pack CRC and embedded pack equality passed.
- Version 1.0.12; BP/RP manifests/dependency synchronized.
- Runtime and Blockbench import not tested. The reported 42 Content Log warnings remain undiagnosed pending the actual log.
- See `RELEASE_README.md`, `STATIC_AUDIT.md`, `PACKAGE_SHA256SUMS.txt` and `BUILD_NOTES.md`.


## 2026-12-20 — Approved Legion 1.0.13 additive model integration

Approved Primal Sovereign v63 Pass21 was added as the fifth model. The four existing models remain preserved; all 59 existing production content files compare byte-identical to the 1.0.12 baseline. Integrated BP/RP manifests and dependency are synchronized at 1.0.13. 145 static checks passed, zero failed. Blockbench GUI import and Minecraft runtime are not tested. See `RELEASE_1.0.13.md`.


## 2026-12-20 — Approved Legion 1.0.14: Dread Executioner Champion restored

The collection now contains six models:
1. Bone Guard Standard
2. Bone Guard Advanced
3. Bone Guard Elite Cult Knight
4. Dread Bastion Champion
5. **Dread Executioner Champion** — original Champion-stage body with separate two-handed halberd
6. **Primal Sovereign Legendary** — upgraded Legendary-stage form of the Executioner

The Champion was restored from the Pass10 source package. Its Pass10 attachable correction uses a single item-slot-bound weapon root, preserves the 66-cube halberd and restores eight Blood Omen locators. No old shared Bone Guard or Bastion files from the Champion source package were allowed to overwrite the newer approved master assets.

Release 1.0.14 static audit: 117 passed, 0 failed. Blockbench GUI import and Minecraft runtime remain untested. See `RELEASE_1.0.14.md`.
