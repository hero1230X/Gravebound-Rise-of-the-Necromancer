# Approved Legion 1.0.13 — Primal Sovereign Integration

## Scope
The frozen Approved Legion 1.0.12 four-model baseline is extended additively with the approved Primal Sovereign v63 Pass21 model and separate Greatblade attachable.

Included models:
1. Bone Guard Standard
2. Bone Guard Advanced
3. Bone Guard Elite — Cult Knight
4. Dread Bastion Champion — frozen R12 Pass08
5. Primal Sovereign — Pass21

Dread Executioner remains excluded.

## Integration
- Both packs and modules are versioned 1.0.13 with fresh UUIDs.
- BP dependency UUID/version exactly matches the integrated RP header.
- Primal Sovereign BP entity, item, equipment loot table, RP client entity, body/Greatblade geometries, textures, attachable, animations, controllers and particle definitions were merged.
- The Pass21 Greatblade afterimage uses the schema-supported `minecraft:emitter_rate_instant` component.
- Existing 1.0.12 production content files were compared byte-for-byte: 59/59 unchanged.
- The original 1.0.12 MCADDON is retained as an immutable checkpoint in the editable source package.

## Summon commands
```mcfunction
/summon gravebound:bone_guard_standard_preview ~ ~ ~
/summon gravebound:bone_guard_advanced_preview ~ ~ ~
/summon gravebound:bone_guard_elite_preview ~ ~ ~
/summon gravebound:dread_bastion_base_preview ~ ~ ~
/summon gravebound:primal_sovereign_legendary_preview_p20 ~ ~ ~
```

## Static validation
- 145 static checks passed; zero failed.
- 78 production JSON files parsed.
- Five BP entities match five RP client entities.
- All 59 pre-existing 1.0.12 production content files remain byte-identical.
- BP/RP manifest UUIDs are unique and dependency metadata matches.
- Pack archive CRC and embedded-pack identity checks passed.
- Pass21 body and Greatblade geometry are byte-identical to the Pass21 source.

## Verification boundary
Blockbench GUI import and Minecraft Bedrock runtime were not tested. The attack callback/property synchronization, attachable controller query, particle locator rendering, equipment appearance, and Android performance still require in-game verification.

## Deliverables
The integrated MCADDON, standalone BP/RP MCPACKs, complete editable source ZIP, static audit and SHA-256 manifest are supplied with the ChatGPT delivery for this release. The package hashes are recorded in the accompanying SHA256 manifest.
