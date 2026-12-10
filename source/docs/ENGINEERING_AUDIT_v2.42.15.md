# Gravebound v2.42.15 — Summoning placement hotfix

## Confirmed root cause
The summon placement scan tested `Block.isSolid` when checking both floor support and entity clearance. The Behavior Pack declares stable `@minecraft/server` 2.11.0. Microsoft documents `Block.isSolid` as pre-release, while `Block.isAir` and `Block.isLiquid` are stable properties. On a stable runtime where `isSolid` is absent, floor support evaluates false at every candidate, so `findLegionSpawnPosition` returns null even on a clear flat floor. This matches the reported "No safe, unoccupied space nearby" failure for all summonable units.

## Fix
- Replaced `isSolid` checks in the summon/navigation geometry scan with stable `isAir` and `isLiquid` checks.
- Added a narrow passable-block allowlist for plants and small surface features; liquids, hazards and solid overhead blocks remain rejected.
- Added a Node regression test that runs the actual extracted placement helper against mock blocks exposing only stable `isAir` / `isLiquid` properties.
- Updated the startup marker and both pack manifests to v2.42.15 so the loaded build can be positively identified.
- Kept the existing pack UUIDs unchanged so worlds retain the same pack identity and can update in place.

## Log interpretation
The localization warnings cite comment-like lines and long multiline text at line numbers beyond the 57-line `RP/texts/en_US.lang` currently in this repository. Those warnings therefore do not originate from the current Gravebound English language file; they likely come from another active Resource Pack or an older installed pack. Check the Content Log after temporarily disabling unrelated packs if they persist.

## Validation limits
Automated source tests and package checks run in CI. This does not substitute for an Android Minecraft runtime test; the corrected package still needs an in-world summon test.
