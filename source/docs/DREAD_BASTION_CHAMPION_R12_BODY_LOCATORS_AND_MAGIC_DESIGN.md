# Dread Bastion Champion — R12 Body Locator Pass, Idle Presentation & Ward Style

## Status

**R12 body locator pass — STATIC VALIDATION PASSED; NOT BLOCKBENCH OR BEDROCK RUNTIME VERIFIED.**

The user's approved Dread Bastion Armoured Warlord / Refinement 11 body is frozen and remains the visual baseline. This pass adds only invisible effect locators to the existing model. It is not a new silhouette, armour redesign, recolour, or equipment build.

## Frozen base design

- Broad, imposing obsidian / cold-gunmetal armoured warlord.
- Tall multi-spired crown helm, narrow Warding Teal eyes and vertical face channel.
- Central chest ward, layered spiked pauldrons, restrained bronze reinforcement, split dark-violet cloth.
- Defensive Champion identity: an immovable frontline bastion. Detailed gameplay mechanics and abilities are deferred until the full Bone Guard evolution tree is profiled.
- Keep the Bastion Maul and Great Bulwark Shield as separate attachable models. Never bake them into body geometry.

## R12 geometry preservation

- Authoritative baseline: exact Bastion host geometry in `Gravebound_Bone_Guard_Full_Progression_01_Source_v1.1.zip`, member `Resource_Pack/models/entity/dread_bastion/dread_bastion_base.geo.json`.
- Geometry ID: `geometry.gravebound.dread_bastion_base`.
- Bones: 29 (27 body bones + `rightItem` and `leftItem`).
- Visible body cubes: 401.
- Texture: exact unchanged 512×512 RGBA approved atlas.
- The approved item anchors are preserved exactly:
  - `rightItem`: `[7.55, 11.25, -2.72]`, parent `bastion_right_gauntlet`.
  - `leftItem`: `[-7.55, 11.25, -2.72]`, parent `bastion_left_gauntlet`.
- An earlier R12 draft incorrectly moved `leftItem` Y to `13.7`. A direct comparison against the actual full-progression source caught this; the geometry is corrected back to `11.25`. Do not reuse the bad draft.
- After stripping only the 16 locator maps, the corrected R12 geometry object is exactly equal to the approved source geometry. Bone names, parents, pivots, rotations, cubes, UVs, identifier and visible bounds all match.

## Added invisible locators

| Bone | Locator | Purpose |
|---|---|---|
| bastion_greathelm | ward_eye_left, ward_eye_right | Narrow eye glow / paired eye pulse |
| bastion_crest | helm_aura | Crown/helm ward motes |
| bastion_torso | chest_ward, chest_pulse | Main ward core and pulse |
| bastion_torso | shelter_origin | Origin for Citadel's Shelter effect sequence |
| bastion_pelvis | belt_ward | Secondary belt rune |
| bastion_left_shoulder | pauldron_ward_left | Left defensive rune |
| bastion_right_shoulder | pauldron_ward_right | Right defensive rune |
| bastion_left_boot | ground_ward_left | Left ground-field anchor |
| bastion_right_boot | ground_ward_right | Right ground-field anchor |
| bastion_root | ground_ward_center | Ground-ring centre |
| bastion_root | aura_center_low, aura_center_high | Lower / upper ward-field reference |
| leftItem | shield_front_ward | Measured shield-face ward origin; follows the off-hand shield |
| rightItem | maul_ground_contact | Measured maul-head ground-contact point; follows the planted weapon |

The shield-front ward and maul-head contact locators are now measured against the separate Equipment_01 meshes and approved hand anchors. Remaining future points (`shield_impact`, `maul_trail_origin`, `maul_impact_face`) remain deferred because combat / ability animation is out of scope.

## Champion visual signature — the Shield Ward Veil

- Ward colour: #58BFA8; pale highlight: #A2E4CE.
- Teal is effect energy only. Do not tint the obsidian armour or recolour the approved atlas.
- The Great Bulwark Shield is the source and focus of the Bastion's protective magic. Its central sigil gives a restrained pulse that travels across a faint, close-fitting ward veil surrounding the entire model.
- The veil follows the Bastion's silhouette at a small distance. Use thin, broken angular segments and a few linked planes around the helm, shoulders, chest, arms and lower legs. It must not become a large spherical bubble or obscure the armour.
- Each pulse begins at the shield face, travels along the left arm and torso, then continues around the helm and back before fading near the lower body. It must read as one coherent field wrapping the whole figure, not a flat one-sided plane.
- The shield sigil is the clearest and brightest source. Chest, eye and pauldron locators answer briefly in sequence. The moving pulse front may have a pale highlight; the resting veil remains almost transparent.
- Keep motes rare and purposeful. No generic fireballs, random lightning, dense fog, permanent bright outline or constant particle cloud.
- Body locators for the current ambient veil: chest_ward, chest_pulse, ward_eye_left, ward_eye_right, pauldron_ward_left, pauldron_ward_right, helm_aura, aura_center_low and aura_center_high. The shelter_origin locator remains reserved for later ability design and is unused in this stage.
- `shield_front_ward` is now present on `leftItem` at `[-7.55, 11.218, -8.24]`; `maul_ground_contact` is present on `rightItem` at `[7.55, 21.4695, -2.72]`. Both are model-space points derived from the Equipment_01 meshes and source-approved attachment pivots. Their in-game tracking / visual placement still needs runtime review.

## Champion showcase idle — the planted Bastion stance

The signature idle should make the Dread Bastion look like a fortress that has stopped walking because nothing can force it to move.

- Keep the feet broad and balanced, torso upright and heavy, shoulders level, and helm forward with at most restrained deliberate tracking.
- Present the Great Bulwark Shield as a defensive wall, angled enough for its face and ward sigil to read clearly.
- Plant the Bastion Maul head-down against / into the ground beside the Bastion, with the gauntlet still controlling the haft. Its weight must visibly rest on the ground rather than look like a light staff being held low.
- The maul head must make convincing ground contact without burying important geometry or clipping through the floor. Exact contact position and inclination must come from the real separate maul mesh and final attachment transform.
- Keep the body almost completely still: no obvious idle bob, repeated torso sway, exaggerated breathing or restless foot movement. The ward pulse and a very small delayed movement in the split violet cloth should provide most of the motion.
- Preserve the approved body silhouette. Do not widen or remodel the body to create the pose.

The planted-maul pose is a deliberate showcase / sentinel idle. It must be separate from the future active-entity pose, where the maul can be held normally in the right hand and the shield in the left. Do not force a live, moving entity to walk with its maul stuck in the ground.

## Foundational Champion animation set — presentation only

- idle_bastion_planted — near-motionless sentinel stance; shield presented; maul head grounded; slow ward veil pulse.
- maul_plant — controlled heavy lowering into ground contact, preserving hand grip and equipment clearance.
- maul_lift — weighty lift from the ground into a natural right-hand carry, with no snapping or hand separation.
- idle_weapon_ready — future active-entity idle with the maul normally held and shield in the left hand.
- walk_heavy — future locomotion foundation: broad foot plants, low body bounce and controlled shoulder counter-sway; weapons remain hand-held.
- turn_heavy — hips / torso lead as one heavy mass; helm follows; shield and maul settle with delayed weight.
- shield_guard_settle — measured adjustment into a stable shield presentation.
- shield_ward_pulse — shield sigil brightens and sends one restrained pulse through the close-fitting full-body veil.
- cloth_settle — minimal delayed movement in the split violet cloth; never overpower the still pose.

The exact identifiers may be refined to match pack conventions, but the planted showcase pose and normal held-weapon state must remain separate.

**No ability design in this stage.** Do not add Citadel's Shelter, Guardian Intercept, Siegebreaker, maul strike combos, combat reactions, AI triggers, cooldowns or gameplay effects here. These belong to the later full Bone Guard evolution-tree profile, when all stages and roles can be designed together.

## Implemented presentation animation prototype

The initial preview-only animation files are now authored:

- `animation.dread_bastion.maul_plant`: 1.55-second controlled lowering; rotates the separate maul by 180° around local Z and settles the rightItem attachment downward by 1.0305 model units.
- `animation.dread_bastion.idle_bastion_planted`: holds the head-down sentinel pose.
- `animation.dread_bastion.maul_lift`: reverses the planted pose into a normal held orientation.
- `animation.dread_bastion.idle_weapon_ready`: separate normal-held pose for the future active entity.
- `controller.animation.dread_bastion.presentation`: preview controller plants the maul once, then enters the planted idle.
- These files are statically parsed and their bone / client references resolve. The controller is for `gravebound:dread_bastion_base_preview` only. The future live entity must not use the planted idle for locomotion.

The final -1.0305 translation is based on the actual outer head cube plane at local Y=10.2195. With the source-approved rightItem pivot Y=11.25 and a 180° local-Z flip, the head plane reaches Y=1.0305; the translation brings its nominal contact to Y=0.0. This is not proof of actual floor contact or a correct in-game grip. The hand / shaft, clipping and head contact still require visual confirmation.

The shield guard-angle animation is not yet authored because its exact arm-facing pose needs inspection. The shield-originating ward particles / emissive implementation are also not yet included. The measured shield-face and body locators are prepared for that next presentation step.

## Separate equipment requirements

- Keep the Bastion Maul and Great Bulwark Shield as separate Bedrock attachables; never bake them into the body geometry.
- Inspect the exact attachable definitions, geometry, texture, item slot, binding expression, copied / host skeleton arrangement, pivots and anchors before editing.
- Measure the maul's true grip point, head bounds, ground contact position and clearance from the feet. Measure shield face orientation, grip, and lower-edge clearance.
- Preserve existing body anchors unless the user explicitly approves a rig change. Do not stack arbitrary offsets to hide an incorrect equipment pivot.
- Add shield-front, shield-pulse, maul-contact or other equipment locators only after the exact meshes and transforms are measured.

## Separate equipment — static transform audit

The current `Equipment_01` assets were compared with the equipment files inside the full-progression v1.1 source archive. The maul geometry, shield geometry, both attachable JSON files and shared 128×128 equipment atlas are byte-identical across those sources.

- **Bastion Maul:** `gravebound:dread_bastion_maul`, geometry `geometry.gravebound.dread_bastion_maul`, 28 cubes, dimensions `14.175 × 21.2895 × 6.1965` model units (`0.8859 × 1.3306 × 0.3873` blocks). Local bounds: min `[-7.0875, -11.07, -3.7395]`, max `[7.0875, 10.2195, 2.457]`.
- **Great Bulwark Shield:** `gravebound:dread_bastion_bulwark_shield`, geometry `geometry.gravebound.dread_bastion_bulwark_shield`, 27 cubes, dimensions `11.904 × 14.8 × 5.968` model units (`0.744 × 0.925 × 0.373` blocks). Local bounds: min `[-5.952, -9.36, -5.52]`, max `[5.952, 5.44, 0.448]`.
- Both attachables have one `root` bone at `[0,0,0]`, bound using `q.item_slot_to_bone_name(context.item_slot)`. The maul item is hand-equipped; the shield item allows off-hand use.
- At the approved anchors, with the host arm in its unrotated reference pose, the maul AABB is `[0.4625, 0.18, -6.4595]` to `[14.6375, 21.4695, -0.263]`; the shield AABB is `[-13.502, 1.89, -8.24]` to `[-1.598, 16.69, -2.272]`.
- Turning the maul 180 degrees around its local Z axis points its broad head down while retaining the same separate mesh. Its calculated head lower extent is around Y=`1.0305` model units from the source anchor, before the required forearm / wrist pose. That is a placement starting point, not proof of floor contact.
- The shield's static lower bound is Y=`1.89` model units in the unrotated anchor frame. The forearm / gauntlet animation will change that bound, so runtime ground clearance and face orientation remain unverified.

This audit is sufficient to begin **drafting** the planted and held presentation poses without changing the weapon meshes. It is not sufficient to certify a final in-game grip or floor contact. Do not add shield / maul effect locators or claim final placement until the animation transforms are viewed in Blockbench and Minecraft Bedrock.

## Champion and Legendary visual rule

Champion and Legendary forms each require their own distinctive magical visual identity and unique animation language. Legendary must exceed Champion in scale, layering, spectacle and animation uniqueness—not merely by adding particles, recolouring or speeding up Champion animations.

Role-specific abilities are designed later as part of the complete Bone Guard evolution-tree profile. Do not invent a standalone Champion ability kit while the wider tree is still being profiled.

## Implementation order

1. R12 body / locator pass — complete; approved R11 visible geometry and texture are unchanged; 16 locator maps total.
2. Separate equipment audit — static source, binding, mesh byte-equality and AABB audit complete; measured locators are placed. Runtime grip, shield orientation and clearance remain unverified.
3. Weapon presentation prototype — maul plant, planted idle, reverse lift and future held idle are authored; next validate the maul pose and then refine shield guard presentation.
4. Ward visual implementation — implement the shield-originating pulse and close-fitting full-body veil using `shield_front_ward` and the existing body locators.
5. Bedrock runtime validation — check attachment, ground contact, pulse continuity, all-side readability, Content Log and Android performance.
6. Later progression-tree stage — design Champion / Legendary abilities and combat animation sequences only after the complete Bone Guard tree has been profiled.

## Static validation evidence

- Exact full-progression v1.1 source comparison: after removing only the 16 locator maps, corrected R12 geometry is exactly equal to the actual source geometry.
- 29 bones; 401 visible cubes.
- All bone names unique; all parent references resolve.
- 16 locator positions are finite three-component vectors.
- Both item anchors match the authoritative source exactly: rightItem [7.55, 11.25, -2.72], leftItem [-7.55, 11.25, -2.72]. An earlier wrong R12 leftItem pivot (Y=13.7) was corrected.
- Texture decode: 512×512 RGBA; texture bytes identical to approved R11 / P11.
- Blockbench ZIP archive CRC passed; packaged geometry re-opened and parsed.

### SHA-256

- R12 geometry: 5a4e398c75ee09edc1c45b2de5a7355e4190e9ae42718c7eeb74d88571df95a3
- Texture (unchanged R11): cba1750b4af57e66fb22a41d0be81a229bdfa1798a201ca92c7e86e7604a1f89
- Locator audit JSON: 674318022dd6deda59725be38c2b83933143594bc34caddaf3253f2247d093f4
- Presentation animation JSON: bf13be69c387136e525a28cc2e2cc090d0160b77495272b1f48c7ed7a899a906
- Presentation controller JSON: c30b925363341e62b7a500eaf67dae622a1fa84bd820e2604b9d7169db16ee5d
- Preview client-entity patch: e3ecd6a1a1b22929b0bdf74bbaa03f297a838a9b094ecdfbdb63ceb4aa190aec
- Body / presentation ZIP: a010ff96bea23007a712fdd1126c849f01be06177448e4db7bf7948c426c6b4b
- Weapon-presentation prototype ZIP: e8fc4a21c4f15e485a5f89eeb9ec9d979f47c8e5e370fe3540d73e03968697b2
- Equipment review ZIP: b43155295504fccdf1b451fb0aaaa8daf1dd59c7b0e2727b9a83040333d4994b

## Presentation pass 02 deliverables\n\n- Dread_Bastion_R12_Presentation_Pass_02.zip — animations, controller, particle JSON, glyph texture, client entity patch and README.\n- Dread_Bastion_R12_Integrated_Presentation.mcaddon — integrated preview add-on based on the full-progression source archive.\n- Dread_Bastion_R12_Integrated_Presentation_RP.mcpack — resource pack component.\n- Gravebound_Bone_Guard_Progression_BP.mcpack — matching behavior pack component.\n- Shield pose: 3-degree wrist settle over 0.65s, then hold. This is intentionally a minimal first pass, not a claim of final facing.\n- Ward sequence: shield/chest (0.38s) → upper body (0.42s) → lower body (0.42s) → repeat. Effects are locator-bound one-shot glyphs with bounded counts.\n\n### Pass 02 hashes\n\n- Presentation ZIP: 132d562339bce9f08f2d0bc340638052423fb88133e551087a68fdf21efd773e\n- Integrated preview MCADDON: c8fcf02b8874ce26d33eef68487226c83201712d32fbd2fd2a98da94335656b0\n- RP MCPACK: fc72ad02cfb3bc3a09da84605deda322dc310be71fdb0df2830ebda81134dc62\n- BP MCPACK: 89e216a8dcdc33d73a97884cde1d242d4eeb6e0670c12bdec5e12953fec7544a\n- Shield pulse particle: 6f3ea0680c733a226b3638953ddd19cb5b3382426594662f13eaa1e5c6f7f9c4\n- Ward veil particle: 2d892d9498d583c4ec32586123273a977f427aceb16d62e9e94b5b8bc806168d\n- Ward glyph texture: 47638ec2501f5185669a5149d64616dbfa64bec5be183e02a45f7044f66b252b\n\n## Runtime boundary

**STATIC VALIDATION PASSED — NOT BLOCKBENCH IMPORT VERIFIED OR MINECRAFT RUNTIME VERIFIED.**

The R12 presentation package contains the corrected host geometry, 16 invisible locators, the separate maul-presentation animation prototype, controller and client-entity patch. It now includes low-count shield-pulse and ward-veil particle systems plus a custom glyph texture. No custom emissive material or continuous geometric forcefield is included. The maul and shield remain separate attachables. No Blockbench application import or Minecraft Bedrock runtime test was performed.


## Presentation pass 03 — separation and corrective fixes

- The earlier pass 02 implementation was wrong for the user's intended visual distinction: it emitted glyph effects at a sequence of body locators, making the shield magic appear only at selected spots and conflating it with model magic.
- Pass 03 separates model magic (small, brighter shifting orbs at the dedicated eye and chest-pulse locators, independent of the approved inbuilt glow) from shield magic (a faint, low-count particle veil emitted from the entity AABB surface to distribute around the full body). No shield veil is emitted at the eyes/chest/pauldrons/boots as discrete locator glyphs.
- The shield's planted showcase hold receives a conservative -1.25 model-unit leftItem position offset. Shield geometry and R12 body geometry/atlas are unchanged. Runtime alignment is not yet verified.
- Bastion preview physics now enables gravity and collision and sets full melee knockback resistance (1.0) to prevent hit-launch behavior.
- Bastion shield, maul and Executioner halberd attachables now define the enchanted aliases expected by controller.render.item_default.
- Six Bone Guard attachables now use exact geometry IDs; the six equipment geometry files are moved under models/entity/bone_guard/equipment/ for geometry discovery.
- Pass 03 artifact hashes: MCADDON 88c7ef4120156c4e9aabd5010cf9b0187cdbe60247fcd678907b5c24bc81ea29; RP 88c3a97db2b6840b2820cc49417c387ad2b7fda5d980426b79876e9f3c13780d; BP ef83516b1a1ba19f8c55c414576e23b4eb981506ef826bec30ca11a3d38f3adf.

Validation boundary: JSON parse, geometry-reference resolution and ZIP CRC checks pass. Not Minecraft runtime tested, not Blockbench application-import verified, and not Content Log / particle / knockback / shield-grip / Android performance verified. See Dread_Bastion_R12_Presentation_Pass_03_README.md in the delivered artifact bundle.


## Presentation pass 04 — equipment slot declaration and restrained polish

- User reported no weapon visible in-game. The custom item definitions lacked explicit `minecraft:wearable` slot declarations. Pass 04 adds `slot.weapon.mainhand` to `gravebound:dread_bastion_maul` and `slot.weapon.offhand` to `gravebound:dread_bastion_bulwark_shield`. Maul remains hand-equipped; shield remains offhand-compatible. This addresses the slot declaration gap but requires in-game confirmation that the spawn equipment table populates the slots and attachables render.
- Added one-time restrained `bastion_cape` settling motion during the initial maul plant/shield set animation; the final idle remains nearly motionless.
- Added a separate subtle shield-sigil pulse at `shield_front_ward`. The full-body veil remains entity-AABB surface motes; eye/chest model orbs remain independent. Veil count/readability was slightly increased while keeping bounded low emission.
- Pass 04 files: `Dread_Bastion_R12_Presentation_Pass_04.mcaddon`, RP MCPACK, BP MCPACK, README and SHA256SUMS in the work artifact bundle.
- Hashes: MCADDON `c587f7f160a3642dc6fb4ce82e1a776adb0a8403447985425421b6c7af450647`; RP `9d58f08481560433a5d1b3e7f0e44b4852cd82d774c7d9b9cac80550c27c436a`; BP `e70c960f36b1898b3812f813cb60ace6b0a9f0f8adb541bb4e9075d819e8f658`.

Validation boundary: all JSON parses; all 14 geometry IDs and attachable/client geometry refs resolve; seven animation definitions and controller/effect/locator refs resolve; package CRCs pass. Approved body geometry and texture are byte-identical to pass 03. No Minecraft runtime or Blockbench app import test has been performed.


## Presentation Pass 06 — restrained animation refinement

**Status: STATIC VALIDATION PASSED (54 assertions); NOT BLOCKBENCH APP-IMPORT VERIFIED; NOT MINECRAFT RUNTIME VERIFIED.**

Pass 06 refines only the existing preview animation/controller files. The approved R11 body, R12 locator-only geometry, 29-bone rig, 401 visible cubes, 16 locators, body atlas, equipment atlas, separate maul mesh and separate shield mesh remain byte-identical to Pass 05.

- Maul plant and reverse lift use 11 sampled smoothstep keyframes per channel. Original durations (1.55s / 1.45s) and exact endpoint transforms are preserved.
- Shield guard settle uses 7 sampled smoothstep keyframes per channel. Its existing final rotation and translation are unchanged.
- Cape settling is now a smaller damped two-stage movement, returning to the neutral pose at 2.2s. It does not loop.
- Controller state changes use short blend windows (0.16s for the intro transition; 0.10s for ward-cycle state changes).
- The champion idle remains static: no breathing, body bob, torso sway, foot shifts, or repeating limb movement.
- Existing shield pulse, full-body veil, and independent eye/chest model-orb effects are unchanged.

Bedrock keyframe interpolation is treated as linear; the easing is approximated with denser sampled keys rather than an assumed spline mode. Static validation confirms all keyframes are ordered, animation references resolve, endpoint transforms are preserved, and no body-bone animation channels were added.

Animation JSON SHA-256: `c6b7c0ed6d5aae6f14dd6bf701a394b5e1bb812f75c3ab903990959c48f4390a`.
Controller JSON SHA-256: `ec52d7de1a4d500f642d2067db293ded207b5b598ba66a5a9ef3d064cc31db8a`.

No Blockbench import or Bedrock runtime test was performed. The actual grip, planted contact, shield facing, cape motion and state blending remain subject to in-game inspection.
