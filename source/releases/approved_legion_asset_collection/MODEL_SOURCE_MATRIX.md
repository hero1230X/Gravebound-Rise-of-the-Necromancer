# Approved Legion Consolidation — authoritative source inventory

## Scope
Bone Guard Standard → Advanced → Elite plus Dread Bastion Champion. Dread Executioner is excluded from this milestone.

## Bone Guard — recovered Test14 source
- User-provided archive: `Gravebound_Bone_Guard_Full_Progression_12_Cult_Knight_Test_14_Source.zip`, uploaded to repository root.
- Extracted path: `source/imports/test14/` on `main`; PR #56 merged at `03871f1647e58855f33113146d9819a8e8b843b1`.
- Contains five preview entities, 14 geometries, nine attachables, BP/RP manifests, item/loot definitions, textures, render controllers, and two Elite Test06 animation files (sword flip/catch and shield brace).
- Test14 audit: 55 JSON files parsed, geometry/entity/attachable checks, pack version/dependency synchronization and nested MCADDON CRC pass. Static only; runtime not verified. 42 reported Content Log warnings remain undiagnosed.
- Approved Elite is the Test13 Cult Knight: silver-white full plate, blood-red cape/front lappets, closed knightly helmet, teal skull chest and shield heraldry.
- Audit says Standard, Advanced, Dread Bastion and Executioner assets are byte-identical to P11. Do not infer P11 Bastion equals later R12 source.

## Dread Bastion — authoritative current source
- Approved R11 body/atlas and Equipment_01 source live in Library under `/Gravebound/Dread Bastion/Approved/` and `Equipment_01/`.
- R12 adds 16 invisible locators to the 29-bone / 401-visible-cube approved body. Approved anchors: rightItem [7.55,11.25,-2.72], leftItem [-7.55,11.25,-2.72].
- Use latest R12 Pass08 source for Champion body, equipment and presentation. Compare its assets with Test14's P11 copies; do not substitute on assumption.

## Dread Executioner — excluded
Frozen Concept30/native Blockbench source exists in Library. Intimidating idle exists in Pass04/05. Pass06 crescent halberd needs substantial rear blade body and face clearance. No attack animations authored. Do not include in this consolidation.

## Reconciliation and build rules
1. Keep only Bone Guard Standard, Advanced and Elite from Test14 for this milestone; do not include its Executioner preview assets.
2. Preserve the approved Test13 Cult Knight Elite model and separate equipment architecture.
3. Integrate Dread Bastion from approved R12 Pass08 source; explicitly compare before replacing any P11 Test14 copy.
4. Preserve identifiers/anchors; synchronize BP/RP versions and BP dependency.
5. Resolve every geometry, texture, attachable, item, loot, render-controller and animation reference.
6. Static validation, Blockbench import and Bedrock runtime are separate gates.
7. Deliver MCADDON, BP MCPACK, RP MCPACK, complete editable source ZIP, README/install notes and SHA-256 checksums.

## Current status — release 1.0.12 built
The four-model Approved Legion package is assembled and statically validated. Bone Guard Standard/Advanced/Elite come from Test14; Dread Bastion is the frozen R12 Pass08 source. Dread Executioner is excluded. The complete editable source ZIP and MCADDON/BP/RP packages were delivered in the conversation. Runtime and Blockbench import remain untested.


## 2026-12-15 reconciliation checkpoint
- R11 source archive and Equipment_01 source archive recovered from Library; R12 body-with-item-anchors geometry and approved atlas also recovered.
- Exact parsed geometry comparison: the 29-bone / 401-cube body-with-item-anchors geometry equals the R11 source archive geometry object. Atlas SHA-256: `cba1750b4af57e66fb22a41d0be81a229bdfa1798a201ca92c7e86e7604a1f89`.
- Important: Dread Bastion R12 Pass08 was already completed and approved before Dread Executioner work began. Its body, maul/shield, presentation animations/controllers, Warding Veil and particle correction are frozen; do not rebuild or reapply them.
- The locator-hash reconstruction is a redundant cross-check only. The remaining work is packaging integration of the completed R12 Bastion assets with Bone Guard Standard/Advanced/Elite from Test14. The collection is still not installable.


## R12 body reconstruction audit — redundant cross-check only
The hash check is supplementary bookkeeping only. It is not a new model build, not the authoritative Pass08 deliverable and not a requirement to modify the Bastion. Preserve the already completed and approved R12 Pass08 assets unchanged.


## Release 1.0.12 source matrix and package record
| Release asset | Authoritative input | Treatment |
|---|---|---|
| Bone Guard Standard | Test14 source ZIP | Preserved from Test14 |
| Bone Guard Advanced | Test14 source ZIP | Preserved from Test14 |
| Bone Guard Elite Cult Knight | Test14 source ZIP | Preserved, including Test06 sword flip/catch and shield brace |
| Dread Bastion Champion | R12 Pass08 source ZIP | 21 production files copied byte-for-byte; frozen |
| Dread Executioner | None | Excluded from installable release |

- Final version: `1.0.12`; four entities, eight items/attachables, four loot tables, 12 geometries, 52 production JSON files.
- Static audit: 21,257 checks passed, zero failures.
- MCADDON SHA-256: `8627327d283e10d1cb12d95d5f6d7db87c46007564f1098fc7add8b9f920c6e3`.
- BP MCPACK SHA-256: `7f2936e1809aa812fd9fb517d67f800ddf0ae458e50419a2e40a2d94544ba281`.
- RP MCPACK SHA-256: `2a6070ab6075957dd9e62606ad531c1956449050a6c5c7790478c69720f01380`.
- Complete source ZIP SHA-256: `10138e4f0ddb3e13224bcd23612bdb6a5f8bc3c52a547d51978ca2ebdc5ac01a`.
- Source archives and exact build recipe are included in the delivered source ZIP.
- Blockbench import and Minecraft runtime: NOT TESTED; 42 reported Content Log warnings remain undiagnosed.
