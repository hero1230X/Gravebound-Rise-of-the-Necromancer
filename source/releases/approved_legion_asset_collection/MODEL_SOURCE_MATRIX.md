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

## Current status
Test14 source is merged to `main` under `source/imports/test14/`. The consolidated collection remains staging-only, not an installable package. Unified pack assembly and consolidated static audit have not yet been performed. Runtime is not verified.


## 2026-12-15 reconciliation checkpoint
- R11 source archive and Equipment_01 source archive recovered from Library; R12 body-with-item-anchors geometry and approved atlas also recovered.
- Exact parsed geometry comparison: the 29-bone / 401-cube body-with-item-anchors geometry equals the R11 source archive geometry object. Atlas SHA-256: `cba1750b4af57e66fb22a41d0be81a229bdfa1798a201ca92c7e86e7604a1f89`.
- The 16 R12 locator maps are enumerated in `Dread_Bastion_R12_Locator_Audit.json`; they are not embedded in the inspected body-with-item-anchors JSON file. Do not claim the R12 locator geometry has been assembled until the maps are applied and revalidated.
- Pass05 equipment attachable corrections, Pass06/07 animation/controller, and Pass08 particle hotfix remain to be assembled from their exact source files. The collection is still not installable.


## R12 body reconstruction audit
The 16 locator maps were applied locally to the approved body-with-item-anchors source. The reconstructed file's SHA-256 matches the expected R12 geometry hash exactly (`5a4e398c75ee09edc1c45b2de5a7355e4190e9ae42718c7eeb74d88571df95a3`); the geometry remains 29 bones / 401 visible cubes and stripping locators reproduces the R11 baseline. See `R12_BODY_RECONSTRUCTION_AUDIT.json`. This is a local source reconstruction, not a Blockbench or Minecraft runtime test, and not yet a consolidated pack asset.
