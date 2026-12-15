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

The corrected R12 file has 29 bones, 401 visible cubes and 16 locators. After stripping only locator maps, the geometry JSON object is exactly equal to the source. The approved 512×512 RGBA body atlas is byte-identical to the source archive.

## Bastion Maul

- Item / attachable identifier: `gravebound:dread_bastion_maul`
- Geometry: `geometry.gravebound.dread_bastion_maul`
- 28 cubes.
- Local AABB: min [-7.0875, -11.07, -3.7395], max [7.0875, 10.2195, 2.457].
- Dimensions: 14.175 × 21.2895 × 6.1965 model units = 0.8859 × 1.3306 × 0.3873 blocks.
- At the approved rightItem anchor, without host-arm rotation, the placed AABB is [0.4625, 0.18, -6.4595] to [14.6375, 21.4695, -0.263].
- The broad head lies on the positive-Y side of the maul's local origin. A 180-degree rotation around local Z flips the head downward while preserving the separate mesh. Its calculated lower head extent is about Y=1.0305 model units from the source anchor before the wrist / forearm is posed.
- The preview animation rotates/translates rightItem and settles it downward by 1.0305 model units, while leaving the maul mesh separate. The right-hand model remains the parent grip reference; visual hand-to-shaft seating must still be checked.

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

## R12 equipment locators

- `leftItem.shield_front_ward`: `[-7.55, 11.218, -8.24]`, derived from the shield's central teal sigil and the approved leftItem pivot.
- `rightItem.maul_ground_contact`: `[7.55, 21.4695, -2.72]`, derived from the broad head-tip contact point and approved rightItem pivot.
- These are model-space points attached to the respective item bones, so they follow their item attachment bones when animated.
- Remaining effect points `shield_impact`, `maul_trail_origin`, and `maul_impact_face` are deferred with combat / ability presentation.

## Weapon presentation animation prototype

The preview-only animation package includes:
- `animation.dread_bastion.maul_plant` — 1.55-second lowering sequence.
- `animation.dread_bastion.idle_bastion_planted` — nearly motionless planted display pose.
- `animation.dread_bastion.maul_lift` — reverse transition to held.
- `animation.dread_bastion.idle_weapon_ready` — future active-entity held pose.
- `controller.animation.dread_bastion.presentation` — preview-only plant-once, then hold controller.

The animation moves only `rightItem`, leaving the maul as a separate attachable. Its -1.0305 model-unit final offset brings the static calculated head contact near Y=0.0, but actual hand grip and ground contact are unverified. The lift and active idle are registered assets, not a finished live-entity state machine.

The shield-originating ward veil is specified and its locators are ready, but particle JSON, emissive/material wiring and the shield-presentation pose are not included yet.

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

- Corrected R12 geometry: `5a4e398c75ee09edc1c45b2de5a7355e4190e9ae42718c7eeb74d88571df95a3`
- R12 body atlas: `cba1750b4af57e66fb22a41d0be81a229bdfa1798a201ca92c7e86e7604a1f89`
- Locator audit JSON: `674318022dd6deda59725be38c2b83933143594bc34caddaf3253f2247d093f4`
- Presentation animation JSON: `bf13be69c387136e525a28cc2e2cc090d0160b77495272b1f48c7ed7a899a906`
- Presentation controller JSON: `c30b925363341e62b7a500eaf67dae622a1fa84bd820e2604b9d7169db16ee5d`
- Preview client-entity patch: `e3ecd6a1a1b22929b0bdf74bbaa03f297a838a9b094ecdfbdb63ceb4aa190aec`
- Body / presentation ZIP: `a010ff96bea23007a712fdd1126c849f01be06177448e4db7bf7948c426c6b4b`
- Weapon-presentation ZIP: `e8fc4a21c4f15e485a5f89eeb9ec9d979f47c8e5e370fe3540d73e03968697b2`
- Equipment review ZIP: `b43155295504fccdf1b451fb0aaaa8daf1dd59c7b0e2727b9a83040333d4994b`

## Runtime boundary

No Blockbench desktop/application import or Minecraft Bedrock launch was performed. Grip alignment, shield facing, maul planted contact, animation playback, full-body ward rendering, Content Log warnings and Android performance are not certified by this static audit. Active ward particle / emissive files are not included.


## 9. Presentation pass 02 — shield pose and ward pulse

- Added shield_guard_settle: a conservative 0.65-second 3-degree rotation of the leftItem attachment, followed by shield_guard_hold. This preserves the existing shield mesh and attachment; it is not a final arm-facing claim.
- Added gravebound:bastion_shield_pulse and gravebound:bastion_ward_veil particle definitions, using a custom 32×32 angular ward glyph texture.
- The controller cycles shield + chest (0.38s), upper body (0.42s), and lower body (0.42s), then repeats. Each stage emits only locator-bound one-shot glyphs; the effect is intentionally sparse and bounded.
- Integrated preview .mcaddon assembled from the full-progression v1.1 source archive. RP and BP header/module/dependency versions are aligned at 1.0.1. Existing BP logic and attachable assets are retained; the R12 body geometry/atlas and preview client entity are overlaid in the RP.
- Pass 02 ZIP SHA-256: 132d562339bce9f08f2d0bc340638052423fb88133e551087a68fdf21efd773e.
- Integrated preview MCADDON SHA-256: c8fcf02b8874ce26d33eef68487226c83201712d32fbd2fd2a98da94335656b0.
- This is static packaging only. No Blockbench application import, Minecraft import/launch, particle render verification, Content Log check or Android performance test has occurred. The glyph-based travelling ward is an initial particle approximation, not a continuous mesh shield or emissive material.


## 10. Presentation pass 03 — distinct model magic, full-body shield veil, and fault corrections

- Corrected the pass 02 conceptual mistake. The shield ward is not a series of particles at eyes/chest/pauldrons/boots. It now uses minecraft:emitter_shape_entity_aabb with surface_only true to distribute faint, sparse motes around the entire entity collision volume. It is intentionally separate from the model's built-in glow.
- Added gravebound:bastion_model_orb, a separate brighter/smaller shifting orb effect at the dedicated eye and chest-pulse locators. Existing inbuilt glow details remain unchanged.
- The planted guard shield hold shifts leftItem down by 1.25 model units. This is a cautious correction only; grip, facing, clipping and the final wrist pose need Bedrock screenshots.
- The Bastion preview now enables gravity and collision and adds full melee knockback resistance (minecraft:knockback_resistance.value = 1.0).
- Added enchanted material/texture aliases to Bastion shield, Bastion maul and Executioner halberd attachables to satisfy the built-in controller.render.item_default alias lookups.
- Corrected six Bone Guard attachable geometry references and moved their six equipment geometry files under models/entity/bone_guard/equipment/ for geometry discovery.
- Pass 03 MCADDON SHA-256: 88c7ef4120156c4e9aabd5010cf9b0187cdbe60247fcd678907b5c24bc81ea29.
- Pass 03 RP SHA-256: 88c3a97db2b6840b2820cc49417c387ad2b7fda5d980426b79876e9f3c13780d.
- Pass 03 BP SHA-256: ef83516b1a1ba19f8c55c414576e23b4eb981506ef826bec30ca11a3d38f3adf.

Validation boundary: all JSON parses, geometry references resolve and nested package CRC checks pass. No Bedrock import/launch, Blockbench app import, Content Log recheck, particle render, shield grip, knockback or Android performance test has occurred.


## 11. Presentation pass 04 — missing weapon slot and visual polish

- Added `minecraft:wearable: {slot: slot.weapon.mainhand}` to the Bastion Maul item and `minecraft:wearable: {slot: slot.weapon.offhand}` to the Great Bulwark Shield item. Retained `minecraft:hand_equipped` for the maul and `minecraft:allow_off_hand` for the shield. The entity equipment loot table and zero-drop settings remain in place. Runtime slot population/rendering still needs confirmation.
- Added a restrained, one-time cape settling animation during the initial planted setup. No idle bob or combat animation was introduced.
- Added one restrained shield sigil pulse at `shield_front_ward`, kept distinct from the entity-AABB full-body veil and dedicated model-orb effects at eyes/chest.
- Pass 04 MCADDON SHA-256: `c587f7f160a3642dc6fb4ce82e1a776adb0a8403447985425421b6c7af450647`.
- Pass 04 RP SHA-256: `9d58f08481560433a5d1b3e7f0e44b4852cd82d774c7d9b9cac80550c27c436a`.
- Pass 04 BP SHA-256: `e70c960f36b1898b3812f813cb60ace6b0a9f0f8adb541bb4e9075d819e8f658`.

**Validation boundary:** JSON parsing, 14 geometry IDs, attachable/client geometry references, seven animation definitions, controller/effect/locator references, body/atlas preservation and ZIP CRC checks pass. No Minecraft runtime item equip, particle render, animation playback, shield alignment or Android performance test has been performed.


## Pass 05 recovery record
Pass 05 corrects the exact user-uploaded Pass 04 package without redesigning the approved R11/R12 Bastion. It restores all six Bone Guard enchanted aliases, converts Bastion maul/shield to mesh-first copied-host-skeleton attachables parented to Bastion's exact rightItem/leftItem anchors, rebases every cube origin and per-cube pivot, removes full knockback resistance, and corrects particle variable identifiers to the documented underscore forms. The 29-bone host skeleton and locators are copied exactly; R12 body and approved atlas remain unchanged. Maul/shield source mesh cube data is preserved under inverse anchor translation. Pack versions are [1,0,3] with synchronized BP dependency. Static audit: 57 JSON documents parsed, 100 assertions passed, final nested archive CRC/JSON checks passed. **Static only; not Blockbench application-import verified and not Minecraft runtime verified.** See `source/releases/dread_bastion_r12_pass_05/STATIC_AUDIT.md`.


## Pass 06 — animation-only refinement

Pass 06 changes animation keyframes and controller blend windows only. The approved R11/R12 host geometry, all 16 locators, maul and shield geometry, equipment atlas, body atlas, item definitions, attachables, anchors, physics and particle definitions are unchanged from Pass 05.

- Maul plant/lift: 11 sampled smoothstep keys per channel; durations and endpoint transforms unchanged.
- Shield settle: 7 sampled smoothstep keys per channel; endpoint transform unchanged.
- Cape: smaller damped two-stage settle, ending neutral at 2.2 seconds; no looping sway.
- Controller: 0.16-second intro blend and 0.10-second ward-state blends.
- No movement was added to the body, limbs, torso, or feet. The idle remains a nearly motionless sentinel pose.

Static audit passed 54 assertions; all 57 pack JSON files parse; body/equipment geometry and both texture atlases are byte-identical to Pass 05; packaged CRCs and nested JSON parse. This is not Blockbench or Bedrock runtime verification. In-game weapon grip, shield facing, maul contact and transition appearance remain unverified.

Pass 06 animation SHA-256: `c6b7c0ed6d5aae6f14dd6bf701a394b5e1bb812f75c3ab903990959c48f4390a`.
Pass 06 controller SHA-256: `ec52d7de1a4d500f642d2067db293ded207b5b598ba66a5a9ef3d064cc31db8a`.
