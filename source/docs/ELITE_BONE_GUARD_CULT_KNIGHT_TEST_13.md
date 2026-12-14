# Elite Bone Guard Cult Knight — Test 13 (Approved Design Reference)

## User approval\n\n**APPROVED AND FROZEN BY THE USER (2026-12-14).** This is the definitive Elite Bone Guard Cult Knight design. Preserve the silver-white full plate, dark blood-red cape/front lappets, closed knightly helmet, and teal skull heraldry on the chest and separate shield. No further redesign or recolour without explicit instruction. The full-progression integration is Test 14; see `ELITE_BONE_GUARD_CULT_KNIGHT_TEST_14.md`.\n\n## User's design brief

A grounded Bone Guard wearing fully enclosed silver-white manufactured plate armour, a dark blood-red cape, and a strong contrasting skull emblem on both chest and shield. The design should feel like a special cult knight while staying within the established Gravebound / Minecraft aesthetic, not becoming spectral, monstrous or excessively ornate.

## Model changes

- Closed great-helm with tapered crown, angled cheek plates, narrow teal eye slit and restrained red brow mark.
- Rebuilt chest as paired sloped breastplates, articulated abdominal lames, side/rear coverage and a compact red enamel field with teal skull insignia.
- Refined compact shoulder caps and fitted arm/leg armour.
- Dark blood-red rear cape and shorter front cloth lappets.
- Separate tapered silver heraldic shield with dark frame, crimson edging and teal skull crest.
- Sword remains a separate silver/graphite/red attachable with its previous flourish animation.

## Rig and equipment preservation

- Host rig: original 69 bones; names, parent links, pivots, rotations, locators and hand anchors unchanged.
- rightItem pivot: [5.32, 10.633000000000001, -0.22000000000000003].
- leftItem pivot: [-5.5440000000000005, 11.01275, -0.6050000000000001].
- Sword and shield attachable geometries: each has 70 bones (equipment mesh first + exact copied 69-bone host skeleton), parented to rightItem and leftItem.
- Both equipment items remain separate; Advanced Test 05 retains 13 byte-identical source assets.

## Static validation

- 27 JSON files parsed.
- 6 geometry files; 346 geometry bones total.
- 611 cubes; all 611 use explicit per-face UVs; no out-of-bounds UV rectangles.
- Geometry IDs unique; bone names unique within each geometry; parent references resolve.
- Client entity ID matches BP entity; body geometry and texture references resolve; enable_attachables is true.
- Render-controller and animation identifiers resolve.
- BP item IDs match attachable identifiers and description.item.
- Sword is configured for mainhand; shield supports offhand; Elite loot table assigns both.
- Copied skeleton metadata matches host exactly for both attachables.
- BP manifest depends on exact RP header UUID and version [1,0,6].
- Outer .mcaddon and nested .mcpack archives pass CRC; JSON in final nested packages parses.

## Runtime status and warning caveat

**DESIGN APPROVED — TEST 13 PACKAGE STATICALLY VALIDATED, NOT RUNTIME VERIFIED.**

Minecraft Bedrock was not launched. The user's report of 42 warnings has not been diagnosed because the actual Content Log was not supplied. These static checks do not prove in-game rendering, alignment, animation, clipping or warning-free runtime. The design itself is now user-approved; the standalone Test 13 candidate package is not runtime verified. The subsequent full-progression integration and its hashes are documented in Test 14.

The multi-angle QA image is a simple geometry cube projection. It excludes the separate attachables because their transforms depend on the host skeleton and are not simulated by that preview.

## Deliverables and SHA-256

- MCADDON: Gravebound_Elite_Bone_Guard_Cult_Knight_Test_13.mcaddon
  610cc3a25409abb496ccfeda765cbcb718c5fb0e1fc6db7949a1a15033c23fcf
- Source ZIP: Gravebound_Elite_Bone_Guard_Cult_Knight_Test_13_Source.zip
  72924b829e3d7d343f2d02062cf91f79cbf01ff92a80f19ef5989bf10fdfce54
- Blockbench ZIP: Elite_Bone_Guard_Cult_Knight_Test_13_Blockbench_Files.zip
  c02d190543a7b2bee0a9a21dc41949c2b23857bf425ae7b53f40c6ef5c75cb08
- Geometry JSON: 846b8a5d28105f5d61203da6b0203e7a4f82b6fb34f67f4c2e52f1ffbc3ab889
- Texture PNG: 0a36d1aac727f1f8d9d836f7c409f1daa0d98f7100ed9211a741c4b13649acb6
