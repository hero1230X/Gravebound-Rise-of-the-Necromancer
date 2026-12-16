# Gravebound Project Progress — 2026-12-16

## Active workstream: Dread Lord Legendary Base Body

### Latest milestone: Pass28 candidate
- Pass26 was rejected for dangling white face blocks, leg armour gaps and poor overall refinement. Pass27 rebuilt the skull/jaw and continuous leg assemblies. Pass28 further integrates antler roots into forward-facing crown sockets, shortens the muzzle, refines the tapered thorax/waist and pectoral armour, and reshapes upper-arm/forearm shells.
- Geometry: 43 bones / 231 cubes. Geometry ID: `geometry.gravebound.dread_lord_legendary_base_pass28`. Preview summon: `/summon gravebound:dread_lord_legendary_preview`. BP/RP version 1.0.33.
- Static validation: 63 JSON files parsed; hierarchy, acyclic parent graph, finite positive cubes, UVs, manifest dependency, geometry reference and package/source ZIP integrity passed. Both leg assemblies pass explicit overlap checks at thigh/knee/greave/boot joints.
- The halberd remains a separate deferred asset. No equipment or gameplay was added.
- **NOT TESTED:** Blockbench GUI import, Minecraft Bedrock runtime, Content Log, animation/clipping or Android performance. Pass28 is a candidate, not approved.

### Pass28 deliverables
- Complete editable source ZIP, including immutable Pass27 checkpoint and Pass28 build script (uploaded to Library)
- MCADDON and separate BP/RP MCPACKs (verified local artifacts; Library upload quota was throttled)
- SHA-256 manifest and static audit
- GitHub release record: `source/releases/dread_lord_legendary_base_pass_28/`

## Other workstreams
- Approved Legion 1.0.12 remains statically validated and awaits user-side Android runtime acceptance.
- Dread Bastion Legendary Sovereign Pass02 remains separate and not runtime approved.
- Dread Executioner Champion Pass13 remains preserved; halberd presentation work is separate from the Dread Lord body.


## Dread Lord Pass29 — 2026-12-16

- Pass28 rejected; Pass27 retained as the immutable surgical-repair baseline, not approved.
- Pass29 adds exactly three overlapping pelvis/hip under-armour cubes to the existing `dl_sovereign_waist` bone to close the waist-to-hip/upper-thigh discontinuity. No other Pass27 geometry changed.
- 43 bones / 244 cubes; BP/RP version 1.0.34. Summon: `/summon gravebound:dread_lord_legendary_preview`.
- Static validation and strict one-bone geometry diff pass; archive CRCs and checksums verified. Pass29 is not approved. Blockbench GUI import and Minecraft runtime are not tested.
- Release record: `source/releases/dread_lord_legendary_base_pass_29/`.
