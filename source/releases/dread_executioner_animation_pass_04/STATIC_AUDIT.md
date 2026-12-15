# Dread Executioner Animation Pass 04 — Static Audit

## Changes
- Added `animation.gravebound.dread_executioner_intimidating_idle` as a separate 2.8-second loop.
- Retained original cloth idle unchanged and played both from the existing stable presentation controller.
- Registered the new animation alias in the Executioner client entity.
- Updated BP/RP versions and BP dependency to 1.0.13.
- No body/halberd geometry, texture, UV, grip, pivot, attachable binding, locator or particle files were changed.

## Static checks
- Production JSON parsed: 58 files.
- Frozen body: 32 bones / 410 cubes.
- Halberd: 44 visible cubes; approved -31.09731 degree orientation preserved.
- All new animation bone names resolve against the frozen geometry.
- Original cloth idle retained; presentation controller references both idle layers.
- BP/RP versions and dependency synchronized at 1.0.13.
- MCADDON embeds exact standalone BP/RP bytes.
- ZIP CRC checks passed for BP, RP, MCADDON and source ZIP.

## Not verified
- Blockbench application import: NOT TESTED.
- Minecraft Bedrock runtime: NOT TESTED.
- Actual visual read of head angle/breathing, weapon grip stability and Android performance: NOT TESTED.
- Flourish, overhead execution and swing trail are not included in this pass.

## SHA-256
See `SHA256SUMS.txt`.
