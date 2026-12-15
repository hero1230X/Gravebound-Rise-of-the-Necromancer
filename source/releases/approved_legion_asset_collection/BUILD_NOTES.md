# Approved Legion 1.0.12 — Build Notes

## Inputs recovered
- `Dread_Bastion_R12_Presentation_Pass_08_Source.zip` — SHA-256 `e4a666042c0a23bd728fda2a86acace74fd75260e996ce63b86820fa9fa68a4d`.
- `Gravebound_Bone_Guard_Full_Progression_12_Cult_Knight_Test_14_Source.zip` — SHA-256 `65717c92e3a27d1ba6845ef75e7d1ebc7c1631278aae8cbee51aa0e62fe3219b`.

## Deterministic integration rule
1. Start with the complete Test14 BP/RP trees.
2. Exclude every Dread Executioner production entity, item, loot table, attachable, client entity, geometry, texture and render controller.
3. Keep Bone Guard Standard, Advanced and Elite exactly from Test14, including Elite Test06 animation sources and registration.
4. Overlay the 21 Dread Bastion production assets from the exact Pass08 source: BP entity/items/loot; RP attachables/client entity/body and equipment geometries/render controller/presentation animations/controller/particles/textures.
5. Retain Test14 header/module UUIDs and set both BP/RP versions and the BP dependency version to `[1,0,12]`.
6. Package standalone BP/RP MCPACKs, then place those exact pack bytes in the MCADDON.
7. Run the full static audit and calculate SHA-256 for all deliverables.

## Preservation
The final Bastion geometry and body atlas hashes match the approved R12 Pass08 values. All 21 overlaid Bastion production files were byte-compared against Pass08 inputs. No Bastion redesign, geometry edit, equipment edit, animation edit or particle redesign was performed.
