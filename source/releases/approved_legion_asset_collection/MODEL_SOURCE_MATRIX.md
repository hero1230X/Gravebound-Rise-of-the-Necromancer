# Approved Legion Consolidation — authoritative source inventory

## Scope
The target is the approved Standard → Advanced → Elite Bone Guard progression plus Dread Bastion Champion. Dread Executioner remains a separate future addition; its intimidating idle exists, but attack animations do not, and the halberd is awaiting visual correction.

## Canonical sources found

### Bone Guard
- Library folder: `/Gravebound/Bone Guard Full Progression 01/`
- Contains the complete P01 v1.1 source ZIP and MCADDON. This is an early baseline, not automatically the current P11/Test14 state.
- Test 14 audit and approved Elite Cult Knight reference exist in the Library and GitHub. Test 14 explicitly says it was built from the exact P11 source ZIP and that Standard, Advanced, Bastion and Executioner assets are byte-identical to that P11 baseline.
- The exact P11/Test14 source ZIP was not located in the inspected Library listings in this pass. Do not substitute P01 for P11 without byte-level comparison.
- Approved Elite: Test13 Cult Knight, silver-white full plate, blood-red cape/front lappets, closed knightly helmet, teal skull chest/shield heraldry. Test14 includes Elite sword flip/catch and shield-brace animation files. Test14 is statically validated but not runtime verified.

### Dread Bastion
- Approved body folder: `/Gravebound/Dread Bastion/Approved/`
- Canonical R11 geometry: `dread_bastion_base_refined11_approved.geo.json`
- Canonical R11 atlas: `dread_bastion_base_atlas.png` (512×512 RGBA)
- R11 source archive: `Dread_Bastion_Refinement_11_Source.zip`
- Equipment source folder: `/Gravebound/Dread Bastion/Approved/Equipment_01/`
- Contains the 29-bone/401-cube body with item anchors, Bastion Maul and Great Bulwark Shield geometries, attachable/item definitions, equipment atlas and R11 source archive.
- R12 adds 16 invisible locators to the approved body. The R12 audit says removing only locator maps reproduces the R11 body geometry exactly. Approved hand anchors: rightItem [7.55,11.25,-2.72], leftItem [-7.55,11.25,-2.72].
- R12 presentation/equipment passes are present in Library; GitHub has Pass05–08 documentation/source fragments. The latest full R12 source ZIP must be recovered and used as the integration source.

### Dread Executioner (excluded from this milestone)
- Library folder: `/Gravebound/Dread Executioner/`
- Frozen Concept30 body source ZIP and native Blockbench source are available.
- Pass04/05 intimidating idle exists. Pass06 crescent halberd needs a solid broad rear blade body and more face clearance. Do not add attack animations; none have been authored.

## Existing GitHub staging
The collection folder already contains six Bone Guard attachable definitions, Bastion preview entity, maul/shield geometry, Pass06 presentation animation/controller and Pass08 ward particle. These are real source blobs copied from tracked releases, but they are not a complete pack.

## Hard rules for consolidation
1. Never replace approved designs with generic `crypt_guardian` geometry.
2. Never assume P01 is byte-identical to P11/Test14; compare exact files.
3. Preserve pack UUIDs/IDs where updating the production line; increment BP/RP versions together and synchronize BP dependency to RP.
4. Keep all weapons/shields as separate attachables with exact approved host anchors.
5. Include Elite Test06 sword flip/catch and shield-brace assets, plus Dread Bastion R12 presentation assets after extracting the latest R12 package.
6. Exclude Executioner attack animations; retain only the approved existing intimidating idle if/when adding its body.
7. Do not call the consolidated pack complete until every geometry, texture, attachable, item, loot, animation/controller and manifest reference resolves and archives pass CRC.

## Current status
Source locations are now identified, but binary extraction/reassembly and full pack build have not been performed in this turn. The workspace remains a source-reconciliation project, not an installable MCADDON.
