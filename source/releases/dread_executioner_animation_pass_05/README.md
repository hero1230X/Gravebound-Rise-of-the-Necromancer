# Dread Executioner — Animation Pass 05: Hand-Anchored Halberd Repair

Pass 04's halberd used a single `root` bone with `binding: q.item_slot_to_bone_name(context.item_slot)`. The user reported that it appeared underground. The exact host geometry has 32 bones; `rightItem` is parented to `dread_right_hand` at `[1.85,19.2,-3.72]`.

Pass 05 replaces that binding with the project-proven copied-host-skeleton / parented-mesh method:
- The 44-cube halberd mesh bone is first in the geometry and parented to `rightItem`.
- Its pivot is the exact host anchor `[1.85,19.2,-3.72]`.
- Every cube origin and explicit per-cube pivot is rebased by that exact anchor vector.
- Cube sizes, rotations, UVs and approved weapon rotation `[0,0,-31.09731]` are preserved.
- The exact 32-bone Executioner host skeleton is appended, with host cubes removed and bone names, parents, pivots, rotations and locators retained.
- Eight Blood Omen blade locators retain grip-relative local offsets.
- Frozen body/atlas, halberd texture, equipment IDs, item/loot setup, particles, animations and render controllers are otherwise preserved.
- BP/RP/dependency versions advance together to 1.0.14 under existing pack UUIDs.

The old weapon mesh was authored around local origin. If dynamic item-slot binding fails to resolve the custom entity's hand, the long shaft can render around the entity/world origin below terrain. The new geometry explicitly includes the host skeleton and parents the mesh to the actual right-hand anchor. This is a source-level correction, not proof of runtime success.

## Test
Import Pass 05 MCADDON, activate its BP/RP, and run:
```mcfunction
/summon gravebound:dread_executioner_champion_preview ~ ~ ~
```
If automatic equipment fails while the body appears:
```mcfunction
/replaceitem entity @e[type=gravebound:dread_executioner_champion_preview,c=1] slot.weapon.mainhand 0 gravebound:dread_executioner_halberd 1
```
Inspect front/side/rear, right-hand grip, left-hand support, ground clearance, particle locator alignment and Content Log.

**Static validation passed. Blockbench application import and Minecraft runtime are NOT tested.** Do not call the weapon fixed until the user confirms its in-game position.


## Artifact storage note
This GitHub release folder tracks the release documentation, audit, checksums and synchronized manifests. The complete editable BP/RP source tree and installable binary packages are delivered as the Pass 05 source ZIP and package files in the ChatGPT conversation; the GitHub connector does not upload binary release assets. Do not treat this documentation folder alone as the complete editable source archive.
