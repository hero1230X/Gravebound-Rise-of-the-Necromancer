# Dread Lord Legendary Base Body — Pass29

**Status: surgical repair candidate; not approved.** Pass29 is based directly on the preserved Pass27 source. Pass28 is rejected and was not used as a source.

## Exact scope

- Preserved all 43 Pass27 bones and all existing geometry for the beast skull, hinged jaw, antlers, crown, neck, torso, cuirass, shoulders, arms, hands, thighs, greaves, boots, tabard and rear mantle.
- Changed exactly one existing bone: `dl_sovereign_waist`.
- Added exactly three overlapping pelvis/hip under-armour cubes to bridge the waist, hip tassets and upper-thigh assemblies.
- Strict geometry diff confirms all other Pass27 bones and all pre-existing waist cubes are unchanged.
- Geometry: `geometry.gravebound.dread_lord_legendary_base_pass29`; 43 bones / 244 cubes; BP/RP version 1.0.34.
- Summon: `/summon gravebound:dread_lord_legendary_preview`.
- No weapon, halberd, animation or gameplay was added.

## Validation

- 63 JSON files parse; unique bone names, parent resolution, acyclic hierarchy, finite positive cube dimensions, UV bounds, source/model geometry equality, RP geometry reference, BP/RP dependency UUID/version, texture decoding and package CRC checks pass.
- Pass27 hero-preview comparison confirms the head and antlers are unchanged; visible geometry differences are confined to the pelvis/hip area (excluding the pass-label text).
- Offline cuboid diagnostic is not a Blockbench or Minecraft render and does not apply hierarchical bone transforms.
- Blockbench GUI import and Minecraft Bedrock runtime are **NOT TESTED**. Pass29 is not approved until the user reviews it in Blockbench and in-game.

The editable source ZIP, MCADDON, separate BP/RP MCPACKs and SHA-256 manifest are delivered as local artifacts. This repository record contains documentation/audit/checksums, not binary packages.
