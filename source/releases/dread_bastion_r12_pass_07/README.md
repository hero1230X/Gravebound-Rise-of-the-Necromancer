# Dread Bastion R12 — Presentation Pass 07

This pass responds to the in-game review: the previous maul presentation read as an exhausted warrior, the Great Bulwark Shield looked medium-sized, and the protective veil was too faint to notice.

## Changes
- Maul: one short, decisive planted-guard settle, followed by a static head-down hold. No repeated lifting cycle.
- Shield: retain the existing 27-cube shield construction, UV layout, texture atlas and attachable anchor; scale the silhouette 2.45x vertically and 1.18x horizontally. The lowest mesh edge is preserved.
- Warding Teal veil: continuous looping emitter distributed over the full entity AABB surface, capped at 36 particles, 22 particles/second, 1.35-second particle lifetime, larger motes and stronger restrained alpha.
- Shield sigil pulse: modest visibility increase.
- Approved R12 body geometry and body atlas remain unchanged.

## Validation boundary
Static JSON parsing, geometry comparisons and archive CRC checks passed. This is not a Blockbench application-import test or a Minecraft Bedrock runtime test. In-game shield fit, weapon grip, particle visibility and Android performance still need user-side verification.

## Deliverables
The complete editable source archive and binary pack packages are supplied as conversation downloads. GitHub stores this textual design/build record; binary packages and source ZIP are not stored here because the available GitHub connector does not support binary release-asset uploads.
