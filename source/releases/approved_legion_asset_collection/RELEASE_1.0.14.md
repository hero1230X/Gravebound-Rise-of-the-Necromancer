# Approved Legion 1.0.14 — Dread Executioner Champion restored

**Status:** packaged and statically validated; not Blockbench-import-verified or Minecraft-runtime-verified.

## Correction and model lineage

The previous 1.0.13 consolidation omitted the distinct Dread Executioner Champion. That was an integration omission, not an intentional retirement. The correct progression is:

- **Champion:** Dread Executioner Champion, with its original body and separate two-handed halberd.
- **Legendary:** Primal Sovereign, the upgraded Legendary-stage form of that Executioner.

Both models are included as separate summonable entities in 1.0.14.

## Six-model collection

1. Bone Guard Standard — `gravebound:bone_guard_standard_preview`
2. Bone Guard Advanced — `gravebound:bone_guard_advanced_preview`
3. Bone Guard Elite Cult Knight — `gravebound:bone_guard_elite_preview`
4. Dread Bastion Champion — `gravebound:dread_bastion_base_preview`
5. Dread Executioner Champion — `gravebound:dread_executioner_champion_preview`
6. Primal Sovereign Legendary — `gravebound:primal_sovereign_legendary_preview_p20`

## Champion restoration scope

Restored from the Dread Executioner Halberd Pass10 source package:

- BP Champion entity, halberd item and equipment loot table.
- RP Champion client entity and render controller.
- Champion body geometry and texture.
- Separate halberd geometry and texture, plus attachable.
- Idle/intimidating presentation animations and controllers.
- Blood Omen body/edge particle definitions and particle texture.
- Eight weapon-local Blood Omen locators.

Pass10's attachment correction is retained: the halberd geometry has one root bound through `q.item_slot_to_bone_name(context.item_slot)` to the main-hand item slot. The halberd retains 66 cubes. Minecraft attaches it to the right-hand item bone; the left-hand shaft alignment is geometric only and is not an independent second-hand constraint.

## Preservation and static validation

- 1.0.13 production files were compared byte-for-byte and preserved; only BP/RP manifests/dependency were intentionally regenerated for version 1.0.14.
- Six BP entity identifiers match six RP client entity identifiers.
- Halberd BP item ID matches the RP attachable ID.
- Champion equipment loot table points to the halberd item.
- Champion geometry, texture, animation/controller and particle references are present.
- Halberd has one item-slot-bound root, 66 cubes and eight locators.
- **117 static checks passed; 0 failed.**
- BP/RP/MCADDON ZIP CRC checks pass; MCADDON contains the exact standalone BP and RP pack bytes.

## Runtime boundary

No Blockbench GUI import or Minecraft Bedrock runtime test has been performed. Rendering, actual grip/pose under engine transforms, Blood Omen particle placement, Content Log and Android performance remain unverified. Do not treat the static audit as runtime approval.

## Summon commands

```mcfunction
/summon gravebound:bone_guard_standard_preview ~ ~ ~
/summon gravebound:bone_guard_advanced_preview ~ ~ ~
/summon gravebound:bone_guard_elite_preview ~ ~ ~
/summon gravebound:dread_bastion_base_preview ~ ~ ~
/summon gravebound:dread_executioner_champion_preview ~ ~ ~
/summon gravebound:primal_sovereign_legendary_preview_p20 ~ ~ ~
```

## Package checksums

- MCADDON: `3b325e8d4a489f1c8f5a3a0bc4058aa89d446cd869dcb8d90d997e324ac08081`
- BP MCPACK: `3e0d9c4b57723faa0f9731599176e4e012c505cdcafdf0d778ff8639bfe727c5`
- RP MCPACK: `bd2ca99a3511ff02cd5c87ed5896d3222d87949f34535820489c9a2bfe6abde3`
- Source ZIP: `641c69d6d85b35cae63ba46414dd6fcf732f4b0aa50cf2de24bccc6458c0ef64`

The installable binaries, complete source ZIP, and the two editable Blockbench files (Champion body and separate halberd) are delivered in the ChatGPT conversation. This GitHub record documents the release; it does not claim that the binary archives are committed as GitHub assets.
