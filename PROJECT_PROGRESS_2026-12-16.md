# Gravebound Project Progress — 2026-12-16

## Active workstream: Dread Lord Legendary Base Body

### Latest milestone: Pass27 candidate (Pass26 rejected)
- Pass26 was rejected by the user for dangling white face blocks, gaps between leg armour and overall unrefined geometry.
- Pass27 rebuilds the skull/jaw from the preserved Champion geometry, removes tiny dangling facial fragments, integrates antler-root collars, widens the neck/gorget transition, reshapes the torso/chest armour and rebuilds thigh/knee/greave/boot assemblies as contiguous overlapping geometry.
- Geometry: 43 bones / 241 cubes. Geometry ID: `geometry.gravebound.dread_lord_legendary_base_pass27`. Preview summon: `/summon gravebound:dread_lord_legendary_preview`. BP/RP version 1.0.32.
- Static validation: 61 JSON files parsed; hierarchy, acyclic parent graph, cube values, UVs, texture, geometry reference, BP/RP dependency and all package/source ZIP integrity checks passed.
- The halberd remains a separate deferred asset. No equipment or gameplay was added.
- **NOT TESTED:** Blockbench GUI import, Minecraft Bedrock runtime, Content Log, clipping or Android performance. Pass27 is a candidate, not approved.

### Pass27 deliverables
- Complete editable source ZIP (includes immutable Pass26 checkpoint and Pass27 rebuild script)
- MCADDON and separate BP/RP MCPACKs
- SHA-256 manifest and static audit
- Library: `/Gravebound/Source Archives/` and `/Gravebound/Builds/`
- GitHub release record: `source/releases/dread_lord_legendary_base_pass_27/`

## Other workstreams
- Approved Legion 1.0.12 remains statically validated and awaits user-side Android runtime acceptance.
- Dread Bastion Legendary Sovereign Pass02 remains separate and not runtime approved.
- Dread Executioner Champion Pass13 remains preserved; halberd presentation work is separate from the Dread Lord body.
