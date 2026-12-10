# Android runtime resource fixes — v2.42.30

## Corrected resource-pack defects

- Added required `rotation: [0, 0, 0]` values to object-form geometry locators that omitted the required child rotation. The audit found 203 affected locators across 22 geometry files. Compact `[x, y, z]` locators remain unchanged.
- Removed empty `bones: {}` objects from particle-only evolution animations. Their particle effects and locator references remain.
- Replaced unsupported `query.is_variant(N)` expressions in client-entity animation selectors with `query.variant == N`. The supported `query.variant` query is accepted in client animation selectors and render controllers; the release gate now models both contexts.
- Aligned Skeletal Thrall's four animation tracks with the actual active approved geometry IDs (`skeletal_thrall_base`, rank variants and evolution variants). These use the humanoid rig bones `torso`, `skull`, `arm_left`, `arm_right`, `leg_left`, `leg_right` and `cleaver`; the separate `skeletal_thrall.geo.json` asset is not the geometry selected by the client entity.
- Repaired Bone Archer's idle, movement, attack and hurt animation tracks to match its current armoured-revenant rig.
- Parent the Bone Archer's `oathbow_stave`, `bowstring` and `drawn_arrow` to `arm_bow`.
- Rebuilt all seven Bone Archer rank/doctrine geometry IDs against the current armoured-revenant rig. The old rank meshes used a different skeleton, so the bow and animation tracks could not follow the new model consistently.

## Automated regression coverage

The source suite now checks:

- Every object-form locator has a three-number rotation; valid compact locator arrays remain accepted.
- No animation retains an empty bone map.
- No client entity retains `query.is_variant()`.
- Skeletal Thrall's selected geometry and animation tracks use the same bone names.
- Every Bone Archer rank, doctrine and evolution geometry has the bow assembly parented to `arm_bow`.
- Bone Archer's animation tracks exist in every geometry ID selected by its client entity.
- The v2.42.30 preparation step rechecks these invariants before packaging.

## Android acceptance checklist

After installing the v2.42.30 `.mcaddon` and activating both packs in a test world:

1. Spawn a Skeletal Thrall. Check its silhouette, texture, idle, walking, attack and hurt animations.
2. Spawn a Bone Archer. Check that the bow is held by the bow arm, not floating or detached.
3. Test Bone Archer Elite, Champion, Legendary, Soul Sniper and Bone Ballista forms, then test its evolution forms.
4. Test the affected evolution animations on Soul Colossus, Grave Lancer, Soul Reaver, Plague Hierophant, Crypt Chariot, Dread Cavalier, Grave Arcanist and Soulweaver.
5. Reopen the content log and confirm the reported geometry-locator, missing-animation-bone and Molang-query errors are absent.

Automated validation does not replace the final Android in-world visual check. Do not mark the release gameplay-verified until this checklist has been run in Bedrock on the target device.
