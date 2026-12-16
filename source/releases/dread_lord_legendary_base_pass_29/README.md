# Dread Lord Legendary Base Body — Pass29

**Status: surgical repair candidate; not approved.** Pass29 is based directly on Pass27. Pass28 is rejected and was not used as a source.

## Exact scope

- Preserved all 43 Pass27 bones and the full existing geometry for the beast skull, hinged jaw, antlers, crown, neck, torso, cuirass, shoulders, arms, hands, thighs, greaves, boots, tabard and rear mantle.
- Changed exactly one existing bone: `dl_sovereign_waist`.
- Added exactly two dark underlying pelvis/hip bridge cubes to connect the existing torso core to the upper thigh cores.
- No weapon, halberd, animation or gameplay was added.
- Geometry: `geometry.gravebound.dread_lord_legendary_base_pass29`.
- Summon: `/summon gravebound:dread_lord_legendary_preview`.

## Validation boundary

Static checks passed for JSON parsing, unique bone names, parent resolution, acyclic hierarchy, finite positive cube dimensions, UV bounds, texture decoding and strict geometry-diff scope (one bone only). Final BP/RP package archives were reopened and CRC-tested; manifests and embedded model paths were checked.

The preview is an offline cuboid diagnostic. It does not apply hierarchical bone transforms and is not a Blockbench or Minecraft render. Blockbench GUI import and Minecraft Bedrock runtime are **NOT TESTED**. This candidate is not approved until the user reviews it in Blockbench.

The editable source ZIP, MCADDON, separate BP/RP MCPACKs and SHA-256 manifest are delivered separately; this repository release record is documentation/audit only, not the binary packages.
