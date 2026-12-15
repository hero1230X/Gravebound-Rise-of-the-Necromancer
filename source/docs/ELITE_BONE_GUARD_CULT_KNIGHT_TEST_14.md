# Gravebound Bone Guard Full Progression 12 — Cult Knight Elite Integration (Test 14)

## Design status

**USER-APPROVED AND LOCKED (2026-12-14):** the Test 13 Elite Bone Guard Cult Knight design. Keep its exact approved appearance: silver-white full manufactured plate, dark blood-red cape and front lappets, closed knightly helmet, and contrasting teal skull heraldry on the chest and separate shield. Do not redesign, recolour, simplify, or reinterpret without explicit user instruction.

## Source and integration

- Base is the exact saved Library copy of `Gravebound_Bone_Guard_Full_Progression_11_Source.zip` (P11 source pack versions [1,0,10]).
- Promoted the approved Test 13 Elite body geometry and atlas into the production Elite Bone Guard entity.
- Promoted the Test 13 separate sword and shield attachable meshes into the production Elite equipment identifiers and geometry paths.
- Preserved the production Elite entity ID `gravebound:bone_guard_elite_preview` and production item IDs `gravebound:bone_guard_elite_sword` / `gravebound:bone_guard_elite_shield`.
- Added the Test 06 sword flip/catch and shield-brace animation assets to the production Elite client entity and sword attachable.
- Standard, Advanced, Dread Bastion, and Dread Executioner entities, body geometry, textures, item definitions, attachables, equipment loot tables, and render controllers are byte-identical to the P11 baseline.
- Elite original rig bone metadata (names, hierarchy, pivots, rotations, locators) remains exactly the P11 69-bone rig. Hand anchors remain rightItem [5.32, 10.633000000000001, -0.22000000000000003] and leftItem [-5.5440000000000005, 11.01275, -0.6050000000000001].
- Elite sword and shield attachables each contain 70 bones: their mesh bone first, followed by the exact 69-bone Elite host skeleton; mesh bones parent to rightItem and leftItem respectively.
- Retained P11 BP/RP UUIDs and incremented all header/module versions from [1,0,10] to [1,0,11]. BP depends on the exact RP header UUID and version; RP has no reverse dependency.

## Static validation

- 55 BP/RP JSON files parsed successfully.
- 14 geometry files checked for unique bone names, resolvable parents, acyclic parent graphs, finite pivots/rotations, positive finite cube dimensions, and UV bounds.
- 5 BP entities matched to 5 RP client entities.
- 9 attachables matched BP item IDs, geometry identifiers, render controllers, texture paths, hand slots, and item definitions.
- Host and attachable animation bone references resolved.
- Elite body: 69 bones, 279 cubes; 256×256 texture; 1,674 explicit UV face entries.
- Elite copied-skeleton weapon geometries: 70 bones each, copied metadata exactly matches host.
- The source-tree comparison found zero unexpected changes to P11 assets; all non-Elite gameplay/visual assets remained byte-identical.
- BP/RP manifest UUID, module version, and dependency version checks passed.
- Final outer MCADDON and both nested MCPACK archives reopened; CRC checks passed; JSON in final nested packs parsed.

## Runtime status and warning caveat

**STATIC VALIDATION PASSED — NOT RUNTIME VERIFIED.**

Minecraft Bedrock was not launched by the assistant. The user's earlier report of 42 Content Log warnings is still undiagnosed because the actual Content Log was not supplied. Static validation does not prove in-game rendering, held-item alignment, cape behaviour, animation playback, clipping, or warning-free runtime. The new integrated Test 14 package requires a fresh Bedrock test.

## Deliverables and SHA-256

- MCADDON: `Gravebound_Bone_Guard_Full_Progression_12_Cult_Knight_Test_14.mcaddon`
  `28199852d00750918daf6fcdcb9f721609e638418448d3d3323aeb7faa21f378`
- Source ZIP: `Gravebound_Bone_Guard_Full_Progression_12_Cult_Knight_Test_14_Source.zip`
  `65717c92e3a27d1ba6845ef75e7d1ebc7c1631278aae8cbee51aa0e62fe3219b`
- Blockbench ZIP: `Elite_Bone_Guard_Cult_Knight_Test_14_Blockbench_Files.zip`
  `447d126f5787d362870ace3cff773e53eb9258719611854e8dd322e54bb9b8bf`
- Elite body geometry: `7e7d7b8ce368f3d4959aecf7327051dc976b2da865444708d76dc30effed97ad`
- Elite texture: `0a36d1aac727f1f8d9a836f7c409f1daa0d98f7100ed9211a741c4b13649acb6`

## Test command

```mcfunction
/summon gravebound:bone_guard_elite_preview ~ ~ ~
```

The other four retained entity summons are listed in the included README. Test the Elite body, sword and shield, sword flourish, shield brace, hand-following, cape and Content Log on the target Bedrock version.
