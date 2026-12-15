# Pass09 Static Audit

- Root cause corrected: entity-space weapon geometry was being used in an attachable/item-local coordinate frame.
- Frozen rightItem anchor: [1.85, 19.2, -3.72].
- Local conversion: subtract [1.85, 19.2, -3.72] from every cube origin, every cube pivot present, and all eight locator offsets.
- Geometry root: name root; pivot [0,0,0]; no external parent; rotation unchanged [0,0,-31.09731].
- Weapon design preserved: 66 cubes; dimensions, UVs, per-cube rotations and texture unchanged.
- Executioner body geometry/texture, item and attachable identifiers, BP item and effect references unchanged.
- BP/RP header/module and BP dependency versions synchronized at 1.0.18.
- 58 production JSON files parse; zero JSON errors.
- Standalone BP/RP MCPACK CRC checks pass; MCADDON contains exactly the two standalone packs byte-identically.
- Source ZIP CRC passes; 104 entries; historical Pass01 native Blockbench source retained. No native Pass09 .bbmodel is claimed.
- SHA-256 verification: all four package checksums pass.
- NOT TESTED: Blockbench application import, Minecraft Bedrock runtime, in-game face clearance, natural two-hand grip, Blood Omen particle alignment, Content Log, Android performance.
