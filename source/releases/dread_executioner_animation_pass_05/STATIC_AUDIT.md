# Pass 05 Static Audit — Dread Executioner Halberd Attachment

**Status: STATIC PASS; Blockbench and Minecraft runtime NOT TESTED.**

- BP/RP manifest versions: 1.0.14; BP dependency UUID/version matches RP header exactly.
- Body geometry: 32 bones / 410 cubes; unchanged from Pass 04.
- Halberd geometry: 33 bones = first-listed weapon mesh + exact 32-bone copied host skeleton; 44 weapon cubes.
- `rightItem` exists in copied skeleton, parented to `dread_right_hand`, pivot `[1.85,19.2,-3.72]`.
- Weapon mesh parent is `rightItem`; mesh pivot exactly matches anchor; approved rotation `[0,0,-31.09731]`.
- Every cube origin and explicit per-cube pivot translated by exact anchor; dimensions, UVs and rotations preserved.
- Eight weapon locators retain grip-relative local offsets.
- Copied-skeleton parent references resolve; hierarchy is acyclic.
- Item, attachable, geometry, texture, render-controller, particle and animation references resolve.
- Frozen body/atlas, halberd texture, item definition, loot table, client entity, particles and animations are preserved; only intended halberd geometry and manifest versions changed.
- Production JSON parses; nested BP/RP archive CRC passes; MCADDON embeds exact standalone BP/RP bytes.

**Not established:** Bedrock attachable rendering, grip contact, world placement, ground clearance, animation following, particle locator visual position, Content Log cleanliness or Android performance. User runtime verification is required.
