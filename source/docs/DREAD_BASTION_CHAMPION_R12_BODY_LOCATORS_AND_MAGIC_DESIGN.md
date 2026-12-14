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
- After stripping only the 14 locator maps, the corrected R12 geometry object is exactly equal to the approved source geometry. Bone names, parents, pivots, rotations, cubes, UVs, identifier and visible bounds all match.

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

The shield-front, shield-impact, maul-trail and maul-impact locators are deliberately deferred until the separate equipment meshes' final transforms and grips are measured.

## Champion visual signature — the Shield Ward Veil

- Ward colour: #58BFA8; pale highlight: #A2E4CE.
- Teal is effect energy only. Do not tint the obsidian armour or recolour the approved atlas.
- The Great Bulwark Shield is the source and focus of the Bastion's protective magic. Its central sigil gives a restrained pulse that travels across a faint, close-fitting ward veil surrounding the entire model.
- The veil follows the Bastion's silhouette at a small distance. Use thin, broken angular segments and a few linked planes around the helm, shoulders, chest, arms and lower legs. It must not become a large spherical bubble or obscure the armour.
- Each pulse begins at the shield face, travels along the left arm and torso, then continues around the helm and back before fading near the lower body. It must read as one coherent field wrapping the whole figure, not a flat one-sided plane.
- The shield sigil is the clearest and brightest source. Chest, eye and pauldron locators answer briefly in sequence. The moving pulse front may have a pale highlight; the resting veil remains almost transparent.
- Keep motes rare and purposeful. No generic fireballs, random lightning, dense fog, permanent bright outline or constant particle cloud.
- Body locators for the current ambient veil: chest_ward, chest_pulse, ward_eye_left, ward_eye_right, pauldron_ward_left, pauldron_ward_right, helm_aura, aura_center_low and aura_center_high. The shelter_origin locator remains reserved for later ability design and is unused in this stage.
- Add shield_front_ward and any additional shield effect locators only after the exact shield grip transform, orientation and bounds have been audited.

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
- Turning the maul 180 degrees around its local Z axis points its broad head down while retaining the same separate mesh. Its calculated head lower extent is around Y=`0.6525` model units from the source anchor, before the required forearm / wrist pose. That is a placement starting point, not proof of floor contact.
- The shield's static lower bound is Y=`1.89` model units in the unrotated anchor frame. The forearm / gauntlet animation will change that bound, so runtime ground clearance and face orientation remain unverified.

This audit is sufficient to begin **drafting** the planted and held presentation poses without changing the weapon meshes. It is not sufficient to certify a final in-game grip or floor contact. Do not add shield / maul effect locators or claim final placement until the animation transforms are viewed in Blockbench and Minecraft Bedrock.

## Champion and Legendary visual rule

Champion and Legendary forms each require their own distinctive magical visual identity and unique animation language. Legendary must exceed Champion in scale, layering, spectacle and animation uniqueness—not merely by adding particles, recolouring or speeding up Champion animations.

Role-specific abilities are designed later as part of the complete Bone Guard evolution-tree profile. Do not invent a standalone Champion ability kit while the wider tree is still being profiled.

## Implementation order

1. R12 body / locator pass — complete; approved R11 visible geometry and texture are unchanged.
2. Separate equipment audit — static source, binding and AABB audit complete; measured transforms are in source/docs/DREAD_BASTION_R12_EQUIPMENT_AUDIT.md. Runtime grip, orientation and shield clearance remain unverified.
3. Equipment presentation and animation — establish planted-maul idle, lift transition, shield presentation and active held-weapon pose against measured transforms.
4. Ward visual implementation — add shield-face effect locators and create the subtle shield-originating pulse / close-fitting full-body veil using existing body locators.
5. Bedrock runtime validation — check attachment, ground contact, pulse continuity, all-side readability, Content Log and Android performance.
6. Later progression-tree stage — design Champion / Legendary abilities and combat animation sequences only after the complete Bone Guard tree has been profiled.

## Static validation evidence

- Exact full-progression v1.1 source comparison: after removing only the 14 locator maps, corrected R12 geometry is exactly equal to the actual source geometry.
- 29 bones; 401 visible cubes.
- All bone names unique; all parent references resolve.
- 14 locator positions are finite three-component vectors.
- Both item anchors match the authoritative source exactly: rightItem [7.55, 11.25, -2.72], leftItem [-7.55, 11.25, -2.72]. An earlier wrong R12 leftItem pivot (Y=13.7) was corrected.
- Texture decode: 512×512 RGBA; texture bytes identical to approved R11 / P11.
- Blockbench ZIP archive CRC passed; packaged geometry re-opened and parsed.

### SHA-256

- R12 geometry: 871b47837454d1c3cee13397208dd73d0fb973c6c2f3b3a7913079c0ba42b698
- Texture (unchanged R11): cba1750b4af57e66fb22a41d0be81a229bdfa1798a201ca92c7e86e7604a1f89
- Blockbench ZIP: 2d60ee1bbfc215ed923bca5d18956a1f1b12ce2e7d7d4a66c456aa910ef037b0
- Locator audit JSON: 21c4fc85895474f38a7ac3a50b9954d065681cefed05d4a1049db31fbde7a1ad

## Runtime boundary

**STATIC VALIDATION PASSED — NOT BLOCKBENCH IMPORT VERIFIED OR MINECRAFT RUNTIME VERIFIED.**

The R12 body package contains the corrected host geometry, invisible locators and presentation/equipment audit documents. It does not contain active particle systems, emissive materials or animation files/controllers. The maul and shield remain separate attachables. No Blockbench application import or Minecraft Bedrock runtime test was performed.
