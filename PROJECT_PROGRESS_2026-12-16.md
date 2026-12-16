# Gravebound Project Progress — 2026-12-16

## Active workstream: Dread Executioner Halberd

### Latest milestone: Pass10 attachment architecture correction
- Pass09 was rejected in-game. Source reinspection found the actual structural fault: its weapon root had neither a model binding nor a parent, while 32 empty host bones remained in the geometry. It also incorrectly transformed the eight weapon-local Blood Omen locator offsets by subtracting the entity anchor.
- Pass10 now uses the documented single-root model-binding method and removes the copied host skeleton. All eight locators are restored to their correct weapon-local offsets.
- Frozen weapon design preserved: 66 cubes, cube origins/dimensions/UVs/pivots/rotations, crescent silhouette, root rotation, texture and item identifiers. Frozen Executioner body geometry and texture unchanged.
- Mathematical two-hand fit: left hand inverse-transforms to weapon-local [-0.00000037,-7.35730929,0], within 0.000001 model units of shaft centreline. Locator positions transform to the blade region. Oriented-box test reports zero head/jaw/antler intersections.
- BP/RP/dependency version 1.0.19. 58 production JSON files parse; package consistency, ZIP CRC and all four SHA-256 values pass.

### Pass10 deliverables
- Gravebound_Dread_Executioner_Halberd_Pass_10.mcaddon
- Standalone BP and RP MCPACKs
- Complete editable source ZIP
- SHA256SUMS.txt
- GitHub release documentation under source/releases/dread_executioner_halberd_pass_10/

### Verification boundary / next gate
Pass10 is structurally and mathematically checked, but it is NOT runtime-approved. Blockbench GUI import, Minecraft Bedrock runtime, actual engine-side attachable rendering, particle alignment, Content Log and Android performance have not been tested. User review in Minecraft is the next gate. Do not begin flourish or attack animations until the weapon is approved.

## Project-wide verification rule
Static JSON/geometry checks, Blockbench application import, and Minecraft Bedrock runtime acceptance are separate gates. Never claim runtime success from static validation. Preserve approved models and historical passes. Batch work and conserve the user's message attempts; ask only for essential runtime feedback.

For chronology see PROJECT_TIMELINE.md; for full design/technical history see PROJECT_MASTER_RECORD.md.


## Pass 13 source-archive integration — 2026-12-16
- Added the Pass 13 Dread Executioner package and editable RP/BP trees to a new additive source ZIP.
- Archive: `Gravebound_Complete_Source_v2.42.14_plus_Dread_Executioner_Pass_13.zip` (16,297,167 bytes).
- 58 JSON files parse; nested and outer ZIP CRC, BP/RP manifest/dependency pairing and required Executioner assets pass.
- Includes the Champion preview and separate halberd; summon: `/summon gravebound:dread_executioner_champion_preview`.
- Pass 13 is not runtime-approved. Flourish and overhead execution are not included; Android/Bedrock and Blockbench validation remain outstanding.
- Important: the archive is v2.42.14 baseline plus Pass 13, not a snapshot of every later GitHub source-tree change. Do not label it the latest repository-wide complete source snapshot.


## Dread Bastion Legendary — Sovereign of the Last Gate, Pass 02
- Concept approved; first separate Legendary model candidate implemented. Pass01 preserved historically; Pass02 is current candidate.
- Preview: gravebound:dread_bastion_legendary_preview; summon: /summon gravebound:dread_bastion_legendary_preview.
- BP/RP 1.0.14, min engine [1,26,60].
- Body 40 bones / 457 cubes; Aegis 30 / 41; Imperial Verdict 30 / 43. Height is +11.58% over Champion by static geometry measurement.
- Static geometry/UV/hierarchy/animation/item/attachable/manifest/package checks pass.
- New abilities remain design-only. Not Blockbench-imported or Bedrock-runtime-tested; no grip, clipping, particle, Content Log or Android acceptance claims.
- Complete additive source ZIP includes v2.42.14 baseline, Executioner Pass13, Approved Legion 1.0.12/R12 Champion, Sovereign Pass01 and Pass02. Caveat: not a full snapshot of every later GitHub main-branch change.


## Dread Executioner Legendary — The Dread Lord, Base Body Pass 01 (2026-12-16)
- User explicitly directed modelling of the Legendary form and required the complete base body first; halberd/equipment remains separate and deferred.
- Approved direction: regal sovereign / monstrous beast hybrid; crown antlers; ornamental segmented armour; hybrid split tabard and flowing rear mantle; silver filigree primary, carved bone secondary, restrained crimson Blood Omen focal details.
- Source: `Gravebound_Complete_Source_v2.42.14_plus_Dread_Executioner_Pass_13.zip` (Pass13 Champion preserved unchanged).
- Pass01 candidate: 51 bones / 524 cubes; 19 added bones / 114 added cubes; 15% vertical and 10% horizontal scale; dedicated 512×512 texture atlas.
- Preview: `gravebound:dread_lord_legendary_preview`; summon: `/summon gravebound:dread_lord_legendary_preview`.
- Deliverables: MCADDON, separate BP/RP MCPACKs, complete editable source ZIP, Bedrock geometry JSON + texture, offline hero/multiview previews, README, static audit and SHA-256 manifest.
- Static checks: 61 JSON files parsed; geometry hierarchy/unique bones/parent references/cube bounds/UVs pass; BP/RP version and dependency pair; all four ZIP CRC checks pass. Original Champion atlas pixel data in UV region y=0..191 is preserved exactly.
- Verification boundary: Blockbench GUI import NOT TESTED; Minecraft Bedrock runtime NOT TESTED; no Legendary halberd, attack animations, combat AI, abilities or progression are implemented.
- Next: refine/accept base body, then model separate Legendary halberd; only afterward add animation and gameplay.


## Dread Lord Legendary Base Body Pass01 — REJECTED
- User's Blockbench inspection found missing hands and inadequate visual distinction from Champion.
- Root cause: Champion torso and limbs were retained and rectangular armour overlays were added; hand/forearm pivots were inconsistent. Existing static checks did not evaluate visual quality.
- Pass01 is rejected and must not be patched forward or represented as approved.

## Dread Lord Legendary Base Body Pass02 — SUPERSEDED
- The first clean-body draft remained too blocky and was replaced by later iterations.

## Dread Lord Legendary Base Body Pass06 — SUPERSEDED BY LATER ITERATIONS
- Pass06 established the corrected head/neck hierarchy and clean body reconstruction.

## Dread Lord Legendary Base Body Pass09 — CURRENT DESIGN ITERATION, NOT APPROVED
- Pass07–Pass09 progressively refine the independent Legendary body while preserving the Champion skull/jaw/antler identity only.
- Pass09: 40 bones / 281 cubes; faceted pectoral shells, sternum insignia, sloped pauldrons, rebuilt hip/thigh/greave/foot armour, widened split tabard, separate hands, refined crown and head/neck bridge.
- Offline JSON, hierarchy, cube-size and UV checks pass. Previews are offline geometry diagnostics only.
- Blockbench GUI import NOT TESTED; Minecraft runtime NOT TESTED. Halberd remains separate and deferred.
- Next: continue visual refinement and inspect all four views; then Blockbench GUI import. Do not claim acceptance or start equipment integration yet.


## Dread Lord Legendary Base Body Pass10–Pass11 — CURRENT ITERATION, NOT APPROVED
- Pass10 tested a narrower tapered torso, but offline preview showed gaps and detached-looking chest plates; rejected as a visual direction.
- Pass11 restores the full torso volume and rebuilds the chest surface with a continuous foundation, faceted pectorals, overlapping ribs and central sternum keel. Secondary cuirass overlays simplified; proven gorget proportions restored.
- Pass11: 40 bones / 275 cubes. Offline JSON/hierarchy/cube-size/UV checks pass. Previews are offline diagnostics only.
- Blockbench GUI import NOT TESTED; Minecraft runtime NOT TESTED. Halberd remains separate and deferred.


## Dread Lord Legendary Base Body Pass12–Pass16 — CURRENT ITERATION, NOT APPROVED
- Pass12–13 refined chest segmentation, shoulder mass, skull scale, gorget and arm articulation.
- Pass14 fixed a major depth-placement error: chest/limb armour had been embedded behind body-core surfaces and was moved forward on the model's -Z front axis.
- Pass15 replaced the monolithic torso mass with tapered overlapping volumes and rib contours, but exposed an upper-chest/gorget continuity gap.
- Pass16 adds a layered upper-chest foundation, angled clavicle transitions and side-seam connections. 40 bones / 293 cubes.
- Offline JSON/hierarchy/cube/UV/texture/package checks pass. Previews are offline diagnostics only. Blockbench GUI import NOT TESTED; Minecraft runtime NOT TESTED.
- Pass16 is NOT APPROVED; the chest still reads too slab-like and needs further surface/proportion refinement. Halberd remains separate.


## Dread Lord Legendary Base Body Pass17 — LATEST ITERATION, NOT APPROVED
- Replaced remaining broad torso masses with stepped upper-thorax, pectoral, lower-rib and waist volumes; added sloped lateral transitions.
- 40 bones / 296 cubes. Offline JSON/hierarchy/cube/UV/texture/package checks pass. Preview remains an offline diagnostic only and still reads blocky.
- Blockbench GUI import NOT TESTED; Minecraft runtime NOT TESTED. Halberd remains separate.


## Dread Lord Legendary Base Body Pass18 — LATEST ITERATION, NOT APPROVED
- Narrower faceted pectoral shells; vertical Blood Omen chest seal; refined pauldron crest rails and split-tabard hems; subtle material-tile engraving.
- 40 bones / 306 cubes. Offline JSON/hierarchy/cube/UV/texture/package checks pass. Hero preview remains offline diagnostic only and still reads too blocky.
- Blockbench GUI import NOT TESTED; Minecraft runtime NOT TESTED. Halberd remains separate.


## Dread Lord Legendary Base Body Pass19–Pass22 — LATEST ITERATION, NOT APPROVED
- Pass19: stepped torso core, lateral rib contours, paired pectoral shells and segmented rib lames.
- Pass20: brighter steel pectoral shells, inset plates, silver ridges, angled clavicle accents and engraved steel texture tile.
- Pass21: modestly enlarged Champion-derived skull/jaw; tapered sloped layered pauldrons.
- Pass22: restrained facial bone structure and paired gorget wings for neck-to-shoulder integration. 43 bones / 307 cubes.
- Offline JSON/hierarchy/cube/UV/texture/pack-reference/ZIP checks pass. Preview remains an offline cuboid diagnostic only.
- Pass22 NOT APPROVED. Blockbench GUI import NOT TESTED; Minecraft runtime NOT TESTED. Halberd remains separate.


## Dread Lord Legendary Base Body Pass23 — LATEST ITERATION, NOT APPROVED
- Tapered thigh and greave cores through knee/ankle; articulated knee caps and shaped toe caps.
- Strengthened separate hands with knuckle guards and short skeletal claw tips.
- 43 bones / 339 cubes. Offline JSON/hierarchy/cube/UV/texture/pack-reference/ZIP checks pass. Preview is an offline cuboid diagnostic only.
- Blockbench GUI import NOT TESTED; Minecraft runtime NOT TESTED. Halberd remains separate.
