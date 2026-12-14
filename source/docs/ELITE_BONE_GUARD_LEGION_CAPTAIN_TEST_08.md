# Elite Bone Guard — Legion Captain Test 08

## Design target

The Elite is the perfected Bone Guard immediately before Champion: a disciplined, intimidating Legion Captain. It remains recognisably a Bone Guard rather than becoming a different creature, hybrid or experimental monster.

The user-approved choices are:
- Closed, fully enclosed captain's greathelm with narrow separate eye slits. No exposed skull, antlers or horns.
- Deep-violet tabard with front and back panels. No cape.
- Subtle, low-contrast Legion insignia. No royal or oversized glowing crest.
- Cold ivory / grey-white bone is the dominant armour material. Dark metal/obsidian is only used for narrow reinforcement, articulation and undersuit areas.
- Complete layered bone cuirass, shoulders, arm guards, waist/faulds, thighs, knees, greaves and sabatons.
- Grounded, proportionate silhouette; preserve the familiar Bone Guard identity.

## Source and output

Test 08 is based on the combined Advanced Test 05 + Elite Test 07 source checkpoint. It is a single installable `.mcaddon` containing:
- Advanced Bone Guard Test 05 (unchanged assets).
- Elite Bone Guard Legion Captain Test 08.
- Existing separate Elite sword and shield attachables, shield brace and sword flip/catch animation files.

Files:
- `Gravebound_Elite_Bone_Guard_Captain_Test_08.mcaddon`
- `Gravebound_Elite_Bone_Guard_Captain_Test_08_Source.zip`
- `Elite_Bone_Guard_Captain_Test_08_Blockbench_Files.zip`

Blockbench files:
- `Elite_Bone_Guard_Captain_Test_08.geo.json`
- `Elite_Bone_Guard_Captain_Test_08_Texture.png`
- `README.txt`

## Technical identifiers

- Host: `gravebound:bone_guard_elite_dual_flourish_test`
- Geometry: `geometry.gravebound.bone_guard_t1_elite_captain_test08`
- Right hand anchor: [5.32, 10.633000000000001, -0.22000000000000003]
- Left hand anchor: [-5.5440000000000005, 11.01275, -0.6050000000000001]
- Host skeleton: 69 bones; remodeled body has 208 cubes.
- Elite sword/shield remain separate attachables; their copied host skeleton metadata matches the remodelled host.
- Pack versions: [1, 0, 2]. BP depends on RP header UUID and version.

## Static validation performed

- 27 JSON files parsed.
- Only expected Elite model/texture/client-entity/manifest source files were changed; Advanced Test 05 assets remain byte-identical to the source checkpoint.
- 69-bone host skeleton and hand-anchor pivots retained.
- Both copied attachable skeletons match the host; item mesh parent references point to rightItem / leftItem.
- Host parent graph resolves and is acyclic.
- BP entity and RP client-entity identifiers match; client entity enables attachables and references the new geometry.
- Mainhand sword and offhand shield item → attachable → geometry chains resolve; wearable slots / flags validated.
- Elite equipment loot table assigns both equipment items.
- Sword flip/catch and shield brace registrations and referenced animation files remain present.
- BP → RP dependency UUID/version, pack/module UUIDs and final archive manifests verified.
- Final `.mcaddon` reopened and ZIP CRC checked successfully.

## Runtime status

**STATIC VALIDATION PASSED — NOT RUNTIME VERIFIED.**

The assistant did not launch Minecraft Bedrock. The previous Test 06 flourish was user-confirmed, but that does not verify the new Test 08 body/texture. User testing is still required for body appearance, clipping, sword/shield placement, shield brace, sword flourish and Content Log output.

## SHA-256

- MCADDON: `a83787538228181c698f98010a756790744e01eb16eb37cb1a3b1e74d2d79801`
- Source ZIP: `635a0bd5b1c543fb4564f0a84c9cf6671dd883f512bb7baf986b99bedd475e11`
- Blockbench ZIP: `f1d7b9aa7c831233635c39cbc1529a9c34158b44b9d43fe1c98d87be94ff0036`

## Summon commands

Elite:
```
/summon gravebound:bone_guard_elite_dual_flourish_test ~ ~ ~
```

Advanced:
```
/summon gravebound:bone_guard_advanced_dual_parent_test ~ ~ ~
```
