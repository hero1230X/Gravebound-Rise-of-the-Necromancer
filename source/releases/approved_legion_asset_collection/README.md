# Approved Legion Asset Collection

This is the working consolidation workspace for the approved Bone Guard Standard → Advanced → Elite progression and the Dread Bastion Champion. Dread Executioner is intentionally outside this milestone until its halberd is visually corrected and accepted.

## Included real source assets
- Bone Guard Standard, Advanced and Elite sword/shield attachable definitions (six files).
- Dread Bastion preview entity definition.
- Dread Bastion maul and Bulwark Shield geometry.
- Dread Bastion Pass 06 presentation animation and animation controller.
- Dread Bastion Pass 08 Warding Veil particle.

## Current state
**Partial source staging only — not an installable add-on.** The exact approved Bone Guard body geometries/textures and sword/shield geometry source files are not present in the tracked GitHub source tree. The authoritative Dread Bastion R12 body geometry and texture are also not present as tracked source files. The attachable definitions alone cannot render the missing models. Dread Executioner source is not part of this milestone; its weapon still needs a substantial rear blade body and face clearance. No Executioner attack animations are included.

Do not substitute similarly named generic crypt-guardian geometry: the available crypt_guardian_champion_bastion file is 11 bones/68 cubes, not the approved Dread Bastion R12 body (29 bones/401 visible cubes).

See MODEL_SOURCE_MATRIX.md and CONSOLIDATION_STATUS.json for exact per-model status and the build gate.

## Verification
The copied source files are present in GitHub and their blob identities match the originating release files. JSON integration, pack assembly, MCADDON build, Blockbench import and Minecraft runtime validation have not been completed. This folder is not directly importable into Minecraft.
