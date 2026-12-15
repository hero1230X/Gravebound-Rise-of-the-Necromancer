# Pass 06 Static Audit — Reforged Crescent Halberd

- Replaced the previous weapon mesh with a new 61-cube crescent fantasy halberd mesh and custom 512x512 pixel-art texture.
- Frozen Executioner body geometry and body texture are byte-identical to Pass 05.
- Exact copied host skeleton retained (32 host bones); mesh-first geometry bone retained.
- Mesh parent rightItem, anchor [1.85,19.2,-3.72], and rotation [0,0,-31.09731] retained.
- Dedicated lower support-hand grip added at the position corresponding to the copied host left-hand anchor.
- Eight Blood Omen locator names and offsets retained.
- Existing attachable/item/loot identifiers, render/particle references and animations retained.
- BP/RP header, module and dependency versions synchronized at 1.0.15.
- All production JSON parsed; nested archives passed CRC; no duplicate archive entries; MCADDON embeds byte-identical standalone BP/RP packs; all four artifact checksums verified.

NOT TESTED: Blockbench app import; Minecraft Bedrock runtime; in-game blade clearance; visual two-hand grip; ground clearance; Content Log; Android performance. Static validation is not runtime approval.
