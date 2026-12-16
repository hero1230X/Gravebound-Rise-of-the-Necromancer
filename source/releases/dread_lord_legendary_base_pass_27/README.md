# The Dread Lord — Legendary Base Body Pass 27

**Status: candidate; not approved. Pass26 is rejected and preserved as history.**

## User-reported Pass26 defects addressed

The user rejected Pass26 because white blocks appeared to hang from the face, the leg armour had visible gaps and the overall model looked unpolished. Pass27 directly addresses those reported defects rather than extending the rejected model with more isolated overlays.

## Pass27 rebuild

- Restores the preserved Pass13 Champion beast-skull and hinged-jaw geometry as the head identity, remapping the skull surfaces to the Dread Lord bone atlas.
- Removes tiny facial/teeth fragments that read as dangling white blocks; adds dark inset eye sockets and fitted cheek/muzzle forms.
- Repositions antler-root geometry and adds overlapping crown-root collars.
- Widens the neck/gorget transition so the skull, neck and torso read as a connected assembly.
- Reshapes the torso into a tapered thorax/waist and rebuilds the cuirass as paired pectoral shells and segmented rib plates.
- Rebuilds thighs, kneecaps, greaves and boots as overlapping continuous assemblies rather than separate floating plates.
- Removes redundant neck guards and isolated hip trim.
- Preserves separate hands, split tabard and rear mantle. **No weapon or equipment is attached.**

## Geometry and package

- Geometry identifier: `geometry.gravebound.dread_lord_legendary_base_pass27`
- Bones: **43**
- Cubes: **241**
- BP/RP version: **1.0.32**
- Preview summon: `/summon gravebound:dread_lord_legendary_preview`

## Static validation

61 JSON files parse; bone names are unique; parent references resolve and the graph is acyclic; cube coordinates and sizes are finite/positive; UV bounds are valid; texture decodes; BP→RP dependency UUID/version matches; preview entity geometry reference resolves; standalone BP/RP MCPACK CRC, nested MCADDON CRC and complete source ZIP CRC pass.

**Not tested:** Blockbench GUI import, Minecraft Bedrock runtime, actual engine rendering, animation, clipping, Content Log or Android performance. The included preview is an offline cuboid diagnostic only.

## Deliverables

Complete editable source ZIP (including immutable Pass26 checkpoint and Pass27 rebuild script), MCADDON, separate BP/RP MCPACKs and SHA-256 manifest are archived in the ChatGPT Library:
- `/Gravebound/Source Archives/Gravebound_Dread_Lord_Pass27_Source.zip`
- `/Gravebound/Builds/Gravebound_Dread_Lord_Pass27.mcaddon`
- `/Gravebound/Builds/Gravebound_Dread_Lord_Pass27_BP.mcpack`
- `/Gravebound/Builds/Gravebound_Dread_Lord_Pass27_RP.mcpack`
- `/Gravebound/Builds/Gravebound_Dread_Lord_Pass27_SHA256SUMS.txt`

Binary assets are preserved in the Library; this GitHub folder is the release record and does not claim the binary packages were committed to GitHub.

## Next gate

Import the exact Pass27 geometry and texture into Blockbench. Review skull/antler root continuity, facial silhouette, neck connection, chest depth, leg armour overlap and rear mantle from all sides. Do not begin the separate halberd until the base body is accepted.
