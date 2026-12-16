# Dread Executioner Halberd — Pass 13 source archive integration

Date: 2026-12-16
Package version: BP/RP 1.0.22; minimum Bedrock engine 1.26.70.
Preview entity: `gravebound:dread_executioner_champion_preview`.
Summon: `/summon gravebound:dread_executioner_champion_preview`.

The delivered additive source ZIP contains the original Pass 13 MCADDON, standalone BP/RP MCPACKs and fully extracted editable BP/RP trees. It includes the Executioner body and separate halberd geometry/textures, attachable/item/equipment chain, preview entity, render controller, Blood Omen particle/controller assets and presentation animations. It also preserves the supporting Bone Guard and Dread Bastion assets shipped in the same package.

Automated integration checks: outer and nested ZIP CRC pass; 58 JSON files parse; BP/RP manifests and dependency match at 1.0.22; required Executioner assets exist. Pass 13 has cloth idle, intimidating idle and static two-hand halberd guard. Halberd flourish and overhead execution are not included.

Not verified: Blockbench import, Minecraft runtime, actual in-game grip/clearance, particles, Content Log and Android performance. Not runtime-approved.

Archive caveat: delivered ZIP is the v2.42.14 full-source baseline plus Pass 13. It is not a snapshot of every later change tracked in the current GitHub source tree.
