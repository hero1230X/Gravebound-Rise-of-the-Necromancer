# Bone Archer — The Revenant Model Line (v2.42.10)

## Design objective
Replace the previous bird-skull / bare-bone humanoid with an armoured undead marksman. The Standard form uses dark forged armour and mourning cloth as its primary materials; bone is limited to carved mask vents, small trophies and edge inlays. The soul-reliquary, hooded war-mask, asymmetric pauldron, quiver and recurved oathbow establish the undead archer identity.

## New rig
The Bone Archer now uses a new rig: `torso_core`, `helm`, `helm_crest`, `shoulder_left`, `shoulder_right`, `mantle`, `mantle_left_tail`, `mantle_right_tail`, `pelvis`, `tasset_left`, `tasset_right`, `leg_left`, `leg_right`, `arm_bow`, `arm_draw`, `oathbow_stave`, `bowstring`, `drawn_arrow`, `soul_reliquary`, `back_sigil`, `quiver_case`, and `quiver_fletching`. No prior `spine_lattice`, `beak_mask`, `draw_arm`, `hook_arm`, `stilt_leg_*`, `bow_frame`, `shoulder_quill`, `back_mantle`, `hood_shell` or `waist_tasset` bones remain in the Bone Archer model.

## Visual identities
- **Standard:** dark violet/obsidian armour, mourning hood and cloak, narrow soul visor, asymmetrical shoulder plate and purple reliquary.
- **Spectral:** lighter wraith armour, broad cyan soul-wings, floating veil plates and halo. Exalted adds a larger wing span and aura structure.
- **Royal:** gold-trimmed imperial armour, layered shoulders, crowned helm, royal banner and ornate bow. Exalted adds extended regalia.
- **Corrupted:** asymmetrical rift armour, jagged growths, mutated claw arm, crimson fissures and torn shroud. Exalted expands the growth silhouette.

Seven complete geometry definitions are kept in `bone_archer_evolution.geo.json`; the Base/Standard entity mesh is in `bone_archer.geo.json`. All are independent full-body meshes. The physical rank/doctrine selection remains on `query.variant`; personal evolution appearance remains on `query.mark_variant`. Behavior Pack gameplay and evolution mapping were not changed.

## Validation boundary
The preview is rasterized from the generated Bedrock JSON cuboids, not captured from Minecraft. Static geometry, texture, JSON, tests and package checks do not prove that the Bedrock renderer displays the model correctly. Animation playback, draw-hand/string alignment, in-game visibility and Android client behaviour still require player testing.
