# Legendary Executioner — B: Primal Sovereign v63

Chosen visual candidate archived as an immutable reference for animation development.

## Candidate contents and source
The user-selected package is named:
`Legendary_Executioner_v63_B_Primal_Sovereign_Blockbench_Files.zip`

It contains:
- v60 B Primal Sovereign character geometry and 512×512 texture.
- v63 Greatblade geometry and 512×512 weapon texture.
- A combined fit-preview geometry/texture (preview only).
- Front, rear, side, tail-profile and three-quarter previews.
- Static audit, character lock audit, README and SHA-256 manifest.

The package is retained as the selected candidate. Do not replace it with older Dread Executioner beast-form, Blood Omen redesign, or Dread Lord geometry.

## Static audit summary
- Character: 49 bones / 262 cubes; identifier `geometry.gravebound.dread_executioner_legendary_v60_b_primal_sovereign`.
- Weapon: 8 bones / 762 cubes; identifier `geometry.gravebound.executioner_primal_sovereign_greatblade_v63`.
- Combined fit preview: 57 bones / 1,024 cubes.
- Character texture hash matches locked v60 source.
- Unique bone names and all parent references resolve.
- Positive cube dimensions, finite geometry values, texture dimensions, UV origin checks and archive CRC passed.
- SHA-256 values are recorded in `SHA256_MANIFEST.json`.

## Important attachment caveat
The combined preview is not a production attachable. Its weapon root is parented to `calamity_root`, while the host's `rightItem` anchor is parented to `calamity_right_hand`. A production attachable must use the copied-host-skeleton / parented-item-bone method and parent the weapon mesh to `rightItem`, with exact anchor-relative coordinate rebasing.

## Visual review notes
- Candidate retained; no geometry or texture edits authorized by this audit.
- Dark preview exposure reduces separation between obsidian, violet cloth and dark metal. Check actual Bedrock lighting before making any texture changes.
- The 762-cube Greatblade warrants Android performance observation after attachable integration.

## Verification boundary
Static geometry and archive checks passed. Blockbench GUI import and Minecraft Bedrock runtime were not performed. The animation design is recorded separately at:
`source/docs/LEGENDARY_EXECUTIONER_PRIMAL_SOVEREIGN_V63_ANIMATION_DESIGN.md`
