# The Dread Lord — Legendary Base Body Pass 26

**Status: visual-test candidate; not approved for production.**

## Scope

Pass 26 is a body-only candidate. The Legendary halberd remains a separate asset and is not attached or integrated.

- Rebuilt the Champion-derived head volume into a narrower beast-skull vault with brow/orbital rims, cheek arches, nasal bridge and temple ridges.
- Preserved the hinged jaw, branching antlers, eye locators and existing facial details.
- Rebuilt the torso foundation with a broad upper thorax, tapered waist, sloped paired pectoral shells, segmented rib lames and central sternum keel.
- Strengthened shoulder-to-arm continuity while retaining separate articulated hands.
- Reduced the over-wide Pass25 lower-leg additions and retained articulated knee, shin and boot forms.
- Rebuilt the rear mantle as broad split cloth panels and added rear scapular armour/spine detailing.

## Geometry

- Geometry identifier: `geometry.gravebound.dread_lord_legendary_base_pass26`
- Bones: **43**
- Cubes: **360**
- Preview summon: `/summon gravebound:dread_lord_legendary_preview`
- BP/RP version: **1.0.31**, dependency UUID/version synchronized.

## Validation

Static validation passed: all 63 JSON files parse; bone names are unique; parent references resolve and the parent graph is acyclic; cube coordinates/sizes are finite and positive; UV bounds are valid; texture decodes; preview entity geometry reference resolves; BP→RP UUID/version dependency matches; standalone MCPACK and nested MCADDON ZIP CRC checks pass. The source ZIP contains the immutable Pass23 checkpoint and sequential Pass24–Pass26 rebuild scripts.

**Not tested:** Blockbench GUI import, Minecraft Bedrock runtime, actual in-engine rendering, animation, clipping, Content Log or Android performance. The four-view/hero previews are offline cuboid diagnostics, not Blockbench screenshots.

## Files

The complete editable source ZIP, MCADDON, separate BP/RP MCPACKs and SHA-256 manifest are archived in the ChatGPT Library under `/Gravebound/Source Archives/` and `/Gravebound/Builds/`. This repository record documents the candidate; the binary ZIP/package assets have not been committed to GitHub.

## Next gate

Import the exact Pass26 geometry JSON and texture into Blockbench. Review the skull silhouette, torso/chest depth, hands, side profile and rear mantle. Do not begin halberd integration until the base body is accepted.
