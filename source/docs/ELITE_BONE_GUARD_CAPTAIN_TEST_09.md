# Elite Bone Guard Captain — Test 09

## User correction and design

Test 08 failed the intended interpretation. The user wanted a Bone Guard wearing manufactured armour, not a skeleton reinforced with extra bone geometry. The rear of the neck was visibly incomplete. The user approved pale silver-steel armour.

Test 09:
- Uses cold pale silver-steel armour, graphite recesses and retained deep-violet cloth.
- Adds a continuous rear neck shell, left/right side neck protection, an upper rear collar lip and a shoulder-to-back yoke to close the rear-neck gap.
- Narrows the closed helmet shell and adds side cheek/temple plates.
- Does not add new bone anatomy or skeletal protrusions.
- Preserves the existing 69-bone host rig and exact hand anchors.
- Preserves separate sword and shield attachables and their animations.
- Leaves Advanced Test 05 assets untouched.

## Static validation

- All JSON files in the combined package parsed.
- MCADDON archive CRC passed.
- Host has 69 bones.
- rightItem pivot: [5.32, 10.633000000000001, -0.22000000000000003].
- leftItem pivot: [-5.5440000000000005, 11.01275, -0.6050000000000001].
- Sword and shield attachables each have 70 bones (equipment mesh bone first, followed by 69 copied host skeleton bones).
- Copied attachable skeleton metadata (bone names, parent links, pivots and rotations) matches host.
- Client entity identifier resolves to `gravebound:bone_guard_elite_dual_flourish_test`.
- Equipment meshes and animations were not modified.

## Runtime status

**STATIC VALIDATION PASSED — NOT RUNTIME VERIFIED.**

Minecraft Bedrock was not launched. User testing is required for rear/side neck coverage, silver-steel appearance in-game, equipment alignment, animation, clipping and Content Log.

## Files and SHA-256

- MCADDON: `Gravebound_Elite_Bone_Guard_Captain_Test_09.mcaddon`
  `c33ae817e165dae35411f3ae1bb61ac4665aa4129682707116cdcfadb265946f`
- Source ZIP: `Gravebound_Elite_Bone_Guard_Captain_Test_09_Source.zip`
  `67f848be81f0b28ef1e61348364c01e561b6efbf608ca26547eef65a09d88c`
- Blockbench ZIP: `Elite_Bone_Guard_Captain_Test_09_Blockbench_Files.zip`
  `e7149ea4b35d1094cf8da67298fd4f29e6d4ad93261ed5512ad9511760a3d400`

Summon Elite:
```
/summon gravebound:bone_guard_elite_dual_flourish_test ~ ~ ~
```

Summon Advanced:
```
/summon gravebound:bone_guard_advanced_dual_parent_test ~ ~ ~
```
