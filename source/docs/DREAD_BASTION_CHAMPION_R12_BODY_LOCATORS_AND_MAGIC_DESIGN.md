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

- Base: exact Dread Bastion geometry from the approved P11 / Test 14 five-entity source package.
- Geometry ID: geometry.gravebound.dread_bastion_base.
- Bones: 29 (27 body bones + rightItem and leftItem).
- Visible body cubes: 401.
- Texture: exact unchanged 512×512 RGBA Refinement 11 atlas.
- rightItem and leftItem anchors remain unchanged.
- All bone names, parent links, pivots, rotations, visible cube origins, sizes, rotations, face UVs, geometry identifier and visible bounds remain unchanged.
- Only 14 locator entries were added to existing animated bones.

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

## Champion and Legendary visual rule

Champion and Legendary forms each require their own distinctive magical visual identity and unique animation language. Legendary must exceed Champion in scale, layering, spectacle and animation uniqueness—not merely by adding particles, recolouring or speeding up Champion animations.

Role-specific abilities are designed later as part of the complete Bone Guard evolution-tree profile. Do not invent a standalone Champion ability kit while the wider tree is still being profiled.

## Implementation order

1. R12 body / locator pass — complete; approved R11 visible geometry and texture are unchanged.
2. Separate equipment audit — inspect the exact Bastion shield and maul attachables; measure grips, orientation, bounds, anchors and shield ground clearance.
3. Equipment presentation and animation — establish planted-maul idle, lift transition, shield presentation and active held-weapon pose against measured transforms.
4. Ward visual implementation — add shield-face effect locators and create the subtle shield-originating pulse / close-fitting full-body veil using existing body locators.
5. Bedrock runtime validation — check attachment, ground contact, pulse continuity, all-side readability, Content Log and Android performance.
6. Later progression-tree stage — design Champion / Legendary abilities and combat animation sequences only after the complete Bone Guard tree has been profiled.

## Static validation evidence

- Exact P11 / Test14 source body comparison: after removing the 14 newly added locator properties, the R12 geometry object is exactly equal to the source geometry.
- 29 bones; 401 visible cubes.
- All bone names unique; all parent references resolve.
- 14 locator positions are finite three-component vectors.
- Both existing item anchors remain present and unchanged.
- Texture decode: 512×512 RGBA; texture bytes identical to approved R11 / P11.
- Blockbench ZIP archive CRC passed; packaged geometry re-opened and parsed.

### SHA-256

- R12 geometry: 6274e88e02282c1402cf6d818dcaaedbc1ebda397905e556ff29cb24ac155848
- Texture (unchanged R11): cba1750b4af57e66fb22a41d0be81a229bdfa1798a201ca92c7e86e7604a1f89
- Blockbench ZIP: 23ea75609f8265b25e23c1d049defc300040ab1d9dd46825fea2e10f346a04c1
- Locator audit JSON: d6cccd48f59437d52ff3f7edcd868f1712fbb194cbcd693d4203796dc503674f

## Runtime boundary

**STATIC VALIDATION PASSED — NOT BLOCKBENCH IMPORT VERIFIED OR MINECRAFT RUNTIME VERIFIED.**

The R12 package contains locator anchors and a design/implementation plan only. It does not contain active particle systems, emissive materials, animation files/controllers, ability triggers, or AI ability logic. The existing R11 equipment assets remain separate and are not being certified for live grip/orientation in this pass.
