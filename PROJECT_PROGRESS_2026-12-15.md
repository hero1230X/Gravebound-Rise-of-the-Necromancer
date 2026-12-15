# Project Progress Snapshot — 2026-12-15

## Current active task
Approved Legion source consolidation: Bone Guard Standard → Advanced → Elite → Dread Bastion Champion. Dread Executioner is excluded from this milestone.

## Latest milestone — Test14 archive recovered
The user uploaded `Gravebound_Bone_Guard_Full_Progression_12_Cult_Knight_Test_14_Source.zip` to the GitHub repository root because direct chat upload was blocked. GitHub Actions successfully extracted it to branch `automation/import-test14-source`, commit `83917e144c33882beb92f971a75c5fe656980827`. PR #56 is open and unmerged: https://github.com/hero1230X/Gravebound-Rise-of-the-Necromancer/pull/56.

The extracted tree contains 87 entries (65 changed files / 142,703 additions), including five preview entities, 14 geometries, nine attachables, BP/RP manifests, items, loot tables, textures, render controllers and the Elite Test06 sword flip/catch and shield-brace animations. The Test14 audit reports 55 JSON files parsed, geometry/entity/attachable checks and nested pack CRC passing. This is static validation only, not Minecraft runtime validation. The reported 42 Content Log warnings remain unresolved.

Earlier timeline notes saying the P11/Test14 ZIP was not found are superseded by this recovery. Do not ask the user to upload it again. Keep Dread Executioner excluded despite its assets being present in the source archive. For Dread Bastion, reconcile against the approved R12 Pass 08 source; Test14 only confirms byte identity to P11 and does not prove P11 equals R12.

## Consolidation status
- Test14 source extracted to a review branch; PR #56 not merged.
- Approved Legion collection remains partial staging, not an installable add-on.
- No unified MCADDON, separate BP/RP MCPACKs or complete consolidated editable source ZIP has been built yet.
- Next: compare and integrate Bone Guard Test14 sources plus approved Bastion R12 Pass 08 sources, then run full static audit and package all deliverables.

## Verification discipline
Static JSON/geometry/reference/ZIP checks, Blockbench import and Minecraft Android runtime acceptance are separate gates. Do not claim runtime success from static validation.

For chronology, detailed decisions and routing, use [PROJECT_TIMELINE.md](PROJECT_TIMELINE.md). For full design/technical history, use [PROJECT_MASTER_RECORD.md](PROJECT_MASTER_RECORD.md).
