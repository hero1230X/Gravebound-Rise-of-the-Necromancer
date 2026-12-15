# Pass 07 Static Audit

- Weapon mesh: 66 cubes (61 retained + throat bridge + four backing plates).
- Body geometry/atlas unchanged from Pass06; body texture SHA-256 `da1895d0a7f3072427ab49e5348103792296cd00392c6ce4fa50e9b606d1d9e4`.
- `rightItem` parent, pivot `[1.85,19.2,-3.72]`, weapon rotation `[0,0,-31.09731]` preserved.
- Copied host skeleton, hand anchors, eight Blood Omen locators, item/attachable/loot identifiers, particle/controller/animation assets preserved.
- 58 production JSON files parse; UV bounds pass; BP/RP manifests/dependency synchronized at 1.0.16.
- ZIP CRC passes for BP, RP, MCADDON and source ZIP; outer MCADDON embeds byte-identical standalone BP/RP.

NOT TESTED: Blockbench application import; Minecraft Bedrock runtime; actual face clearance, grip, culling, Content Log or Android performance. Review candidate only.
