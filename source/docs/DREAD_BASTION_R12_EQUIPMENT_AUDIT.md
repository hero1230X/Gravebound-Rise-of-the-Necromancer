# Dread Bastion R12 — Separate Equipment & Presentation Audit

**Status: STATIC VALIDATION PASSED. NOT BLOCKBENCH APP-IMPORT VERIFIED. NOT MINECRAFT BEDROCK RUNTIME VERIFIED.**

## Scope

This audit covers the approved R11 Dread Bastion host rig, the R12 locator-only body, and the separate `Equipment_01` Bastion Maul / Great Bulwark Shield assets. It does not redesign any geometry or add gameplay abilities. The planted showcase idle, held-weapon state and shield-originating ward veil remain presentation work; all abilities are deferred until the complete Bone Guard evolution tree is profiled.

## Authoritative source correction

The source of truth used for the host rig is:

- Archive: `Gravebound_Bone_Guard_Full_Progression_01_Source_v1.1.zip`
- Member: `Resource_Pack/models/entity/dread_bastion/dread_bastion_base.geo.json`

A prior R12 draft used an incorrect left item anchor. The approved source values are:

| Bone | Pivot | Parent |
|---|---:|---|
| `rightItem` | [7.55, 11.25, -2.72] | `bastion_right_gauntlet` |
| `leftItem` | [-7.55, 11.25, -2.72] | `bastion_left_gauntlet` |

The prior erroneous leftItem value was [-7.55, 13.7, -2.72]. It has been corrected. The previous claim that all anchors were unchanged must be treated as retracted for that draft.

The corrected R12 file has 29 bones, 401 visible cubes and 14 locators. After stripping only locator maps, the geometry JSON object is exactly equal to the source. The approved 512×512 RGBA body atlas is byte-identical to the source archive.

## Bastion Maul

- Item / attachable identifier: `gravebound:dread_bastion_maul`
- Geometry: `geometry.gravebound.dread_bastion_maul`
- 28 cubes.
- Local AABB: min [-7.0875, -11.07, -3.7395], max [7.0875, 10.2195, 2.457].
- Dimensions: 14.175 × 21.2895 × 6.1965 model units = 0.8859 × 1.3306 × 0.3873 blocks.
- At the approved rightItem anchor, without host-arm rotation, the placed AABB is [0.4625, 0.18, -6.4595] to [14.6375, 21.4695, -0.263].
- The broad head lies on the positive-Y side of the maul's local origin. A 180-degree rotation around local Z flips the head downward while preserving the separate mesh. Its calculated lower head extent is about Y=0.6525 model units from the source anchor before the wrist / forearm is posed.
- Animation should move the actual right arm / hand and attachment bone. Do not bake a planted maul into the body or alter the maul mesh just to fake the stance.

## Great Bulwark Shield

- Item / attachable identifier: `gravebound:dread_bastion_bulwark_shield`
- Geometry: `geometry.gravebound.dread_bastion_bulwark_shield`
- 27 cubes.
- Local AABB: min [-5.952, -9.36, -5.52], max [5.952, 5.44, 0.448].
- Dimensions: 11.904 × 14.8 × 5.968 model units = 0.744 × 0.925 × 0.373 blocks.
- At the approved leftItem anchor, without host-arm rotation, the placed AABB is [-13.502, 1.89, -8.24] to [-1.598, 16.69, -2.272].
- Static lower edge is Y=1.89 model units (0.1181 blocks) in the unrotated anchor frame. The arm / wrist pose changes that; it is not a confirmed runtime ground clearance.

## Attachables, items and equipment chains

- Both attachables use a single `root` bone with pivot [0,0,0] and binding `q.item_slot_to_bone_name(context.item_slot)`.
- Bastion Maul item has `minecraft:hand_equipped: true`.
- Great Bulwark Shield item has `minecraft:allow_off_hand: true`.
- Host client entity identifier matches the behavior entity: `gravebound:dread_bastion_base_preview`.
- Host geometry reference resolves to `geometry.gravebound.dread_bastion_base`.
- Host client entity enables attachables.
- The Behavior Pack manifest dependency points to the Resource Pack header UUID at the matching version.
- Equipment loot table assigns the Maul and Great Bulwark Shield to main-hand and off-hand slots respectively.
- Equipment_01 maul geometry, shield geometry, both attachable JSONs and shared 128×128 equipment atlas are byte-identical to the matching files in the full-progression v1.1 source package.

## Champion presentation implications

1. Keep the body, maul and shield separate.
2. The showcase idle is a near-motionless sentinel stance: shield presented as a defensive wall, maul held by the gauntlet with its head planted beside the Bastion.
3. Keep that pose separate from the future active-entity idle, where the maul is normally held in the right hand and the shield remains on the left.
4. Use a restrained Warding Teal pulse from the shield sigil that sweeps around a close-fitting protective veil over the full silhouette. Do not use a large sphere, thick outline or random particle cloud.
5. The measured maul bounds give a plausible starting orientation for the planted pose, but a Blockbench pose review and Bedrock runtime check are still required before deciding the exact wrist rotation / translation or declaring ground contact.
6. The shield's static bounds do not certify its clearance or facing while the left forearm is posed. Validate front, side and rear views.
7. Do not design Champion abilities or combat sequences until the complete Bone Guard evolution tree is profiled.

## Validation and hashes

Static checks performed:

- JSON parsing for body, equipment geometries and attachable definitions.
- Exact source geometry equality after stripping locator maps.
- Bone count, visible cube count, locator count and exact item-anchor pivots.
- Both separate equipment AABBs and unit conversions.
- Attachables' identifiers, geometry references, texture references, render-controller names, root bindings and root pivots.
- Item identifiers and main-hand / off-hand component flags.
- Resource/Behavior manifest dependency direction and UUID/version match in the reviewed source package.
- Equipment_01 geometry / attachable / atlas bytes compared against the full-progression v1.1 source.
- Blockbench ZIP archive CRC and contained JSON parse.

Hashes:

- Corrected R12 geometry SHA-256: `871b47837454d1c3cee13397208dd73d0fb973c6c2f3b3a7913079c0ba42b698`
- R12 texture SHA-256: `cba1750b4af57e66fb22a41d0be81a229bdfa1798a201ca92c7e86e7604a1f89`
- Corrected R12 Blockbench ZIP SHA-256: `2d60ee1bbfc215ed923bca5d18956a1f1b12ce2e7d7d4a66c456aa910ef037b0`
- Equipment review ZIP SHA-256: `075227e27179ad22471458c7f2f49a55728a8dfccd5d12c1a245f8514593cefe`
- Locator audit JSON SHA-256: `21c4fc85895474f38a7ac3a50b9954d065681cefed05d4a1049db31fbde7a1ad`

## Runtime boundary

No Blockbench desktop/application import or Minecraft Bedrock launch was performed. Grip alignment, shield facing, maul planted contact, full-body ward rendering, animation playback, Content Log warnings and Android performance are not certified by this static audit.
