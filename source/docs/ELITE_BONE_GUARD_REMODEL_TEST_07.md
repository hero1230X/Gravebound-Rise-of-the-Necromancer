# Elite Bone Guard Visual Remodel — Test 07

**Status: STATIC VALIDATION PASSED; NOT RUNTIME VERIFIED.** Test 07 changes the Elite body geometry and atlas. The user has runtime-confirmed the previous combined Test 05 + Test 06 package, including the Elite flourish, but that does not verify this remodel.

## Purpose

Rebuild the Elite Bone Guard so its appearance follows the established Abyssal Legion palette and reads as a higher evolution than Advanced, while preserving the separate working sword/shield attachables and the sword flourish.

## Combined package

- Installable add-on: `Gravebound_Advanced_and_Elite_Remodel_Test_05_07/Gravebound_Advanced_and_Elite_Remodel_Test_05_07.mcaddon`
- Source ZIP: `Gravebound_Advanced_and_Elite_Remodel_Test_05_07_Source.zip`
- MCADDON SHA-256: `2e8ac6e571d72923135be005bce7d86e564d30d86d3f6f118f3da589fbd20db8`
- Source ZIP SHA-256: `4a78dc5533748b009492807d2c095035ed25e906c9bec0d49c9f053932672557`
- BP MCPACK SHA-256: `2c32cc38d85c3664695eabcda3c56f0761a67ae3559bd73b27cabebc2ee0db77`
- RP MCPACK SHA-256: `cdcb44de8f4afad2dae8a88c69b7efc0a91d030122785acef744a90c2a75c28e`
- BP/RP header and module versions: `[1,0,1]`; BP depends on the matching RP header UUID/version, with no reverse dependency.

## What changed

- Replaced the P11 Elite body armour/helmet cubes with a new layered, fully enclosed armour design.
- Removed the antler silhouette in favour of a compact crowned war-helm with separated visor eyes and enclosed jaw.
- Rebuilt the cuirass as a broad split chest plate with overlapping abdominal lames and a restrained central violet inset.
- Retained a heavier shield-side pauldron and a more mobile sword-side shoulder.
- Rebalanced the Elite atlas from the warmer bronze/gold bias to cold steel/gunmetal, near-black obsidian, cold bone/silver and dark violet, retaining the original atlas layout/UV mapping needed by Elite equipment.
- The body geometry contains 69 bones and 305 cubes. Its exact P11 Elite rig metadata (bone names/order, parents, pivots, rotations and locators) is preserved. The original hand anchors remain:
  - `rightItem`: `[5.32, 10.633000000000001, -0.22000000000000003]`
  - `leftItem`: `[-5.5440000000000005, 11.01275, -0.6050000000000001]`
- Skull and jaw bones remain in the hierarchy, but their underlying exposed anatomy cubes are hidden beneath the enclosed helmet. This does not change the copied-skeleton attachment hierarchy.

## Preserved assets

- Advanced Test 05 body, texture, client entity, attachables, equipment geometry, animation, render controller, Behavior Pack items and loot assignment remain byte-identical to the previous combined package. Shared manifests are version-bumped only.
- Elite sword and shield geometry assets remain byte-identical: sword mesh 20 cubes, shield mesh 34 cubes.
- Each Elite attachable still contains 70 bones: its equipment mesh bone first, followed by the exact copied 69-bone Elite rig.
- Elite copied-skeleton attachment pivots, hand transforms, item identifiers, wearable slots, item definitions, loot table, render controller, shield-brace animation JSON and sword flip/catch animation JSON remain unchanged.
- Only the Elite host geometry is remodelled and the Elite host/sword/shield texture pointers now use the new cool-palette atlas. The original atlas is retained in the RP as a separate unused file.

## Test commands

Advanced:
```mcfunction
/summon gravebound:bone_guard_advanced_dual_parent_test ~ ~ ~
```

Elite:
```mcfunction
/summon gravebound:bone_guard_elite_dual_flourish_test ~ ~ ~
```

## Static validation

- Parsed all 27 JSON files.
- Verified the new Elite body retains 69 bones and the exact P11 Elite skeleton metadata.
- Verified both hand-anchor names and exact pivots.
- Verified the two Elite attachable geometries each retain 70 bones and the exact copied 69-bone skeleton metadata.
- Verified all remodelled geometry cubes have positive dimensions and explicit UV rectangles remain inside the 256×256 atlas.
- Verified the new atlas dimensions and all three Elite texture references (host, sword attachable, shield attachable).
- Verified the Advanced Test 05 body/texture/equipment/animation/client-entity/render-controller assets remain unchanged.
- Verified Elite sword/shield geometry, shield-brace animation, sword-flourish animation, item/loot definitions and render-controller assets remain unchanged.
- Verified BP→RP dependency UUID/version alignment and version increment to `[1,0,1]`.
- Reopened the final `.mcaddon`, both nested `.mcpack` files, and the source ZIP; archive CRC tests passed.

## User test required

This remodel itself has **not** been tested in Minecraft. Import the combined add-on update and summon both entities. Confirm the Advanced test remains unchanged, then inspect the Elite body and palette from multiple angles, both separate items, shield brace, sword flourish and return-to-grip, hand seating/clipping, and Content Log. The assistant did not launch Minecraft and cannot claim the remodelled Elite is runtime-correct until the user reports the result.
