# Gravebound Approved Legion 1.0.12

## Included entities
1. Bone Guard Standard
2. Bone Guard Advanced
3. Bone Guard Elite — approved Cult Knight
4. Dread Bastion Champion — approved R12 Pass08

Dread Executioner is intentionally excluded.

## Downloads
The ChatGPT delivery for this milestone contains:
- `Gravebound_Approved_Legion_1.0.12.mcaddon`
- `Gravebound_Approved_Legion_BP_1.0.12.mcpack`
- `Gravebound_Approved_Legion_RP_1.0.12.mcpack`
- `Gravebound_Approved_Legion_1.0.12_Source.zip`
- `Gravebound_Approved_Legion_1.0.12_SHA256SUMS.txt`

The binary packages are delivered in the conversation. This GitHub release folder stores the text audit, source matrix, build notes and checksums; the available GitHub connector does not upload binary release assets.

## Install
Import the MCADDON into Minecraft Bedrock 1.26.70+, enable its Behavior Pack in the test world, and let the matching Resource Pack dependency activate. The separate MCPACK files are provided for manual pack installation/troubleshooting.

Summon previews:
- `/summon gravebound:bone_guard_standard_preview ~ ~ ~`
- `/summon gravebound:bone_guard_advanced_preview ~ ~ ~`
- `/summon gravebound:bone_guard_elite_preview ~ ~ ~`
- `/summon gravebound:dread_bastion_base_preview ~ ~ ~`

Remove/disable older duplicate Gravebound pack copies while testing updated packs with the same UUID family.

## Source provenance
- Bone Guard tiers: exact Test14 source archive.
- Dread Bastion: exact approved R12 Pass08 source archive, copied unchanged for all 21 Bastion production assets.
- Pack UUID family: retained from Test14; BP/RP versions advanced together to 1.0.12.
- Complete editable source ZIP includes both immutable input archives and the final BP/RP source trees.

## Verification
Static validation passed: 52 production JSON files parsed; 21,257 checks passed; zero static failures. ZIP CRC, nested pack byte identity, identifier references, geometry, rigs, UV bounds, atlases, manifests and Bastion Pass08 preservation were checked.

Blockbench application import and Minecraft runtime are NOT TESTED. The reported 42 Content Log warnings remain undiagnosed. User-side Android testing is the remaining acceptance gate.
