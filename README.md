# Gravebound — Rise of the Necromancer

Repository source and project records for the Minecraft Bedrock add-on.

## Current workstreams (2026-12-16)

- **Approved Legion 1.0.14:** six models — Bone Guard Standard, Advanced, Elite Cult Knight, Dread Bastion Champion, Dread Executioner Champion with separate two-handed halberd, and Primal Sovereign Legendary. 117 static checks pass; Blockbench import and Minecraft runtime remain untested. See `source/releases/approved_legion_asset_collection/RELEASE_1.0.14.md`.
- **Dread Executioner Legendary — The Dread Lord:** user-directed active workstream. Legendary Base Body Pass29 is the latest separate surgical-repair candidate (43 bones / 244 cubes); summon `/summon gravebound:dread_lord_legendary_preview`. Pass28 is rejected. Pass27 is the immutable repair baseline. Pass29 adds only three overlapping pelvis/hip under-armour cubes to `dl_sovereign_waist`; all other Pass27 geometry is unchanged. Halberd remains separate and deferred. Blockbench import and Bedrock runtime are not tested.
- **Dread Executioner Champion / Pass13:** preserved as the immutable source baseline; its separate-halberd runtime approval and later flourish/overhead execution animation remain separate gates.
- **Dread Bastion Legendary:** user-approved concept, **Sovereign of the Last Gate**, implemented as a separate preview candidate in Pass02. Pass01 is retained as a historical checkpoint. Pass02 is statically validated but not Blockbench-imported or Minecraft-runtime-approved.

## Sovereign preview

- Entity: gravebound:dread_bastion_legendary_preview
- Summon: /summon gravebound:dread_bastion_legendary_preview
- BP/RP version: 1.0.14; minimum declared engine [1,26,60].
- Separate body geometry/atlas, Last Gate Aegis off-hand attachable, and Imperial Verdict main-hand attachable.
- Static validation passed for JSON, geometry hierarchy, UVs, animation references, attachment anchors, manifests/dependency and package integrity.
- Ability concepts are design-only; production gameplay/evolution integration is not implemented.

## Source and verification discipline

Read PROJECT_MASTER_RECORD.md and PROJECT_TIMELINE.md before changing approved assets. Preserve frozen releases and historical passes. Every delivery must include editable source, manifests/dependencies, package checksums and a static audit. Static validation, Blockbench application import and actual Bedrock runtime are separate gates; never infer runtime success from source checks.

The consolidated Pass02 source archive is an additive bundle of the v2.42.14 baseline and later isolated workstreams (Executioner Pass13, Approved Legion 1.0.12/R12 Champion, Sovereign Pass01/Pass02). It is **not** a byte-for-byte snapshot of every later change on current GitHub main. See project records and the package's complete source index for the exact included content and caveat.

## Project records

- Project master record: PROJECT_MASTER_RECORD.md
- Project timeline: PROJECT_TIMELINE.md
- Current progress snapshot: PROJECT_PROGRESS_2026-12-16.md
- Sovereign design specification: source/docs/DREAD_BASTION_LEGENDARY_SOVEREIGN_DESIGN.md
- Sovereign Pass02 static release record: source/releases/dread_bastion_legendary_sovereign_pass_02/README.md


## Dread Lord Legendary preview

- Entity: `gravebound:dread_lord_legendary_preview`
- Summon: `/summon gravebound:dread_lord_legendary_preview`
- Base Body Pass01: 51 bones / 524 cubes; 19 added bones / 114 added cubes; 15% vertical and 10% horizontal scale increase.
- Pass01 is a static visual preview only. It has no Legendary halberd attachment, attack animations, combat AI, abilities or progression integration.
- Offline static validation passed. Blockbench GUI import and Minecraft Bedrock runtime are not tested.
- See `source/docs/DREAD_EXECUTIONER_LEGENDARY_DREAD_LORD_DESIGN.md` and `source/releases/dread_executioner_legendary_dread_lord_pass_01/README.md`.


## Dread Lord Legendary modelling status

- Pass01 was rejected after Blockbench inspection due missing/poorly presented hands and insufficient distinction from Champion. Do not use it as an accepted build.
- Pass02 was superseded as too blocky. Pass03–Pass09 are subsequent clean-body iterations.
- Pass09 is the current design iteration (40 bones / 281 cubes): faceted chest armour, sloped pauldrons, rebuilt leg armour, widened split tabard, separate hands and refined crown/head-neck integration. The Champion skull/jaw/antler identity is retained. Offline structural checks pass; Blockbench GUI import and Minecraft runtime are NOT TESTED. It is NOT APPROVED for release.
- Keep the halberd separate until the base body is visually accepted.


- Pass10 tested a narrower torso but exposed gaps and detached-looking chest plates in its offline preview; rejected as a visual direction.
- Pass11 is the latest iteration (40 bones / 275 cubes): restores the full torso volume, adds a continuous chest foundation with faceted pectorals, overlapping ribs and a central sternum keel, simplifies secondary overlays and restores proven gorget proportions. Offline structural checks pass; previews are diagnostics only. Pass11 is NOT APPROVED. Blockbench GUI import and Minecraft runtime are NOT TESTED.
- Keep the halberd separate until the base body is visually accepted.


- Pass12–Pass13 refined chest segmentation, shoulder mass, skull scale, gorget and arm articulation. Pass14 fixed a depth-placement error where front-facing armour was embedded behind the body/limb cores. Pass15 replaced the monolithic torso with tapered overlapping volumes but exposed an upper-chest/gorget gap. Pass16 adds a layered upper-chest foundation, angled clavicle transitions and side-seam connections (40 bones / 293 cubes).
- Pass16 is the latest iteration but is NOT APPROVED: the chest still reads too slab-like in the offline diagnostic. Offline structural/package checks pass; Blockbench GUI import and Minecraft runtime are NOT TESTED. Keep the halberd separate until the base body is visually accepted.


- Pass17 replaces remaining broad torso masses with stepped upper-thorax, pectoral, lower-rib and waist volumes and sloped lateral transitions (40 bones / 296 cubes). Offline structural/package checks pass, but the offline preview still reads blocky. Pass17 is NOT APPROVED; Blockbench GUI import and Minecraft runtime are NOT TESTED. Halberd remains separate.


- Pass18 narrows/facets the pectoral shells, changes the chest focal plate to a vertical Blood Omen seal, refines pauldron crest rails and tabard hems, and adds subtle material-tile engraving (40 bones / 306 cubes). Offline structural/package checks pass, but the offline preview still reads too blocky. Pass18 is NOT APPROVED; Blockbench GUI import and Minecraft runtime are NOT TESTED. Halberd remains separate.


- Pass19–Pass22 progressively rebuilt the torso, chest armour, skull presentation, pauldrons and neck transition. Pass19 introduced stepped torso masses and segmented ribs; Pass20 improved steel chest plates and material definition; Pass21 enlarged the beast skull/jaw modestly and refined pauldrons; Pass22 added facial bone structure and gorget wings (43 bones / 307 cubes).
- Pass22 is the latest candidate, NOT APPROVED. Offline structural/packaging checks pass; previews are offline diagnostics only. Blockbench GUI import and Minecraft runtime are NOT TESTED. Halberd remains separate.


- Pass23 refines lower-body anatomy with tapered thighs/greaves, articulated knee caps and shaped toe caps, and strengthens hands with knuckle guards and short skeletal claw tips (43 bones / 339 cubes). Offline structural/package checks pass; preview remains an offline diagnostic. Pass23 is NOT APPROVED; Blockbench GUI import and Minecraft runtime are NOT TESTED. Halberd remains separate.


### Dread Lord Legendary Base Body Pass26

- Latest body-only candidate: `source/releases/dread_lord_legendary_base_pass_26/`.
- 43 bones / 360 cubes; static structural/package checks passed. It is NOT APPROVED until Blockbench review. Minecraft runtime is NOT TESTED.
- Complete editable source ZIP, MCADDON, separate BP/RP MCPACKs and SHA-256 manifest are archived in the ChatGPT Library; see the release record for exact scope and verification limits.


### Dread Lord Legendary Base Body Pass27

- Candidate release record: `source/releases/dread_lord_legendary_base_pass_27/`.
- 43 bones / 241 cubes; static validation passed. NOT APPROVED until Blockbench review; Minecraft runtime NOT TESTED.
- Pass26 is rejected and preserved as an immutable checkpoint. Pass27 source ZIP, MCADDON, BP/RP MCPACKs and SHA-256 manifest are archived in the ChatGPT Library.


### Dread Lord Legendary Base Body Pass28

- Candidate release record: `source/releases/dread_lord_legendary_base_pass_28/`.
- 43 bones / 231 cubes; static validation passed. NOT APPROVED until Blockbench review; Minecraft runtime NOT TESTED.
- Complete editable Pass28 source ZIP is archived in the Library. Package files are verified local deliverables; binary Library uploads were throttled.


## Current Dread Lord modelling status — 2026-12-16

Pass28 is rejected. Pass27 is the working baseline for surgical repairs only. Pass29 is the latest candidate: it preserves all Pass27 geometry except three overlapping pelvis/hip under-armour cubes added to `dl_sovereign_waist` to close the waist-to-hip/upper-thigh discontinuity (43 bones / 244 cubes). Summon: `/summon gravebound:dread_lord_legendary_preview`. It is NOT APPROVED. The offline preview does not apply hierarchical bone transforms; Blockbench GUI import and Minecraft runtime are NOT TESTED. The halberd remains separate. See `source/releases/dread_lord_legendary_base_pass_29/README.md`.


## Approved Legion 1.0.14 — Dread Executioner Champion restored (2026-12-20)

The Approved Legion is now a **six-model** collection. Release 1.0.14 restores the separate Dread Executioner Champion and its Pass10 two-handed halberd alongside the upgraded Primal Sovereign Legendary. The Champion is not a replacement for the Legendary, and the Legendary is not a replacement for the Champion.

- Champion entity: `gravebound:dread_executioner_champion_preview`
- Champion summon: `/summon gravebound:dread_executioner_champion_preview`
- Equipment: separate `gravebound:dread_executioner_halberd` item/attachable.
- Pass10 attachment correction: single weapon root bound with `q.item_slot_to_bone_name(context.item_slot)`; 66 weapon cubes and eight Blood Omen locators retained.
- 1.0.13's five existing models were preserved byte-for-byte in production content; only pack manifests/dependencies were versioned to 1.0.14 and Champion-exclusive assets were added.
- Static audit: 117 passed, 0 failed. Blockbench GUI import and Minecraft runtime are NOT tested. Main-hand attachment is to the rightItem bone; left-hand shaft fit is geometric, not a second-hand constraint.
- Installable MCADDON, standalone BP/RP MCPACKs and complete editable source ZIP were delivered separately in the ChatGPT conversation; binary archives are not claimed as GitHub uploads.
- Release record: `source/releases/approved_legion_asset_collection/RELEASE_1.0.14.md`.
