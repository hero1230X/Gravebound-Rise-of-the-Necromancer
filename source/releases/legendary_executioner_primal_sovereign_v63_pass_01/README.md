# Primal Sovereign v63 — Pass 01

Isolated Bedrock preview integrating the locked v60 B Primal Sovereign body, separate v63 Greatblade attachable, and first Sovereign idle.

## Install and summon

Import `Primal_Sovereign_v63_Pass_01.mcaddon` and activate both packs.

```mcfunction
/summon gravebound:primal_sovereign_legendary_preview ~ ~ ~
```

The preview entity equips `gravebound:primal_sovereign_greatblade_v63` through its equipment table. If the body appears but the Greatblade does not, isolate rendering from automatic equipment assignment with:\n\n```mcfunction\n/replaceitem entity @e[type=gravebound:primal_sovereign_legendary_preview,c=1] slot.weapon.mainhand 0 gravebound:primal_sovereign_greatblade_v63 1\n```

## Implementation

- Character source: v60, 49 bones / 262 cubes, 512×512 texture.
- Weapon source: v63, 8 mesh bones / 762 cubes, 512×512 texture.
- Character geometry and source texture remain frozen; the isolated body geometry changes only its identifier.
- Production-form attachable contains the copied 49-bone host skeleton and the 8-bone Greatblade hierarchy (57 bones / 1,024 total cubes).
- Weapon parent bone is first and intentionally points forward to copied `rightItem`, parented to `calamity_right_hand` at [7.7, 18.3, -3.4]. All weapon cube origins and explicit pivots are rebased using that exact anchor.
- The 3.6-second idle animates 12 existing torso/head/jaw/mantle/rear-cloth/tail bones. Arms, hands and `rightItem` are not animated during idle.

## Grip decision

The Greatblade's short authored grip aligns to the right-hand anchor. The frozen left-hand pivot is far across the torso and cannot naturally reach that handle span without changing the chosen geometry or creating an implausible reach. Pass 01 therefore uses a right-hand carry. Do not force a two-handed pose.

## Validation boundary

Static checks pass for all 15 JSON files, identifiers and paths, BP→RP dependency, hierarchy, bone references, cube dimensions, finite coordinates, UV extents, texture dimensions/byte preservation, animation/controller links, and nested archive CRCs.

**Not tested:** Blockbench GUI import, Minecraft runtime, actual hand-following and grip alignment, clipping/culling, Content Log, or Android performance. This pass is a runtime-review candidate, not runtime-approved.

Detailed implementation and audit: see `STATIC_AUDIT.json`, `SHA256_MANIFEST.json`, and `SOURCE_PACKAGE.md`.
