# The Dread Lord — Legendary Base Body Pass 28

**Status: visual candidate; not approved. Pass26 remains rejected.**

## Pass28 refinements

- Brought the antler roots forward into the visible skull-crown depth plane and added overlapping crown sockets.
- Shortened the muzzle while retaining the preserved Champion beast-skull identity and hinged jaw.
- Reshaped the thorax/waist into a stepped, tapered silhouette.
- Increased the visibility of the silver pectoral shells and segmented rib armour.
- Reshaped upper-arm and forearm shells to reduce the square block silhouette.
- Preserved the continuous Pass27 thigh/knee/greave/boot assembly, separate hands, split tabard and rear mantle.
- No weapon or equipment attached; the halberd remains separate.

## Geometry and package

- Geometry ID: `geometry.gravebound.dread_lord_legendary_base_pass28`
- 43 bones / 231 cubes
- BP/RP version 1.0.33
- Summon: `/summon gravebound:dread_lord_legendary_preview`

## Static validation

63 JSON files parse; bone names are unique; parent references resolve and the parent graph is acyclic; cube coordinates/sizes and UVs are valid; BP→RP dependency UUID/version matches; preview geometry reference resolves. Both leg assemblies pass explicit overlap checks at thigh/greave, knee/thigh, knee/greave and greave/boot transitions. Antler root and crown socket have positive Y/Z overlap. Both MCPACKs, nested MCADDON and complete source ZIP pass CRC checks.

**Not tested:** Blockbench GUI import, Minecraft Bedrock runtime, actual engine rendering, animation, clipping, Content Log or Android performance. Offline previews are cuboid diagnostics only.

## Deliverables and preservation

The complete editable Pass28 source ZIP (including the immutable Pass27 source checkpoint and Pass28 builder script) is uploaded to the ChatGPT Library at `/Gravebound/Source Archives/Gravebound_Dread_Lord_Pass28_Source.zip`.

The MCADDON, separate BP/RP MCPACKs and SHA-256 manifest were created and locally verified. Library uploads for these four package files were throttled after the source ZIP succeeded; they are provided as verified local downloads in the chat. This GitHub record does not claim the binary packages were committed to GitHub.

## Next gate

Import the exact Pass28 geometry and texture into Blockbench. Inspect crown-root connection, skull/face, neck, chest, arm silhouette, leg armour continuity and rear mantle from all sides. Do not begin the separate halberd until the base body is accepted.
