# Gravebound v2.42.19 — visibility, hitbox and owner interaction pass

## Confirmed faults and corrections
- Removed five invisibility effects applied to allied skirmishers, Veil Stalker doctrine units and Wraiths around afterimage/flame particle cues. Player Shadow Step retains its player-only invisibility effect.
- Added owner-filtered `minecraft:interact` entries to all 24 ownable undead. On Android touch controls, the owner gets a **Command Undead** action; tapping toggles Follow and Guard Position. Other players and wild entities cannot use the owner interaction.
- Raised collision-box heights to cover complete geometry/evolution forms: Skeletal Thrall 2.70, Crypt Guardian 3.25 and Bone Archer 3.15 blocks. The previous boxes were shorter than the models.
- Added regression tests for owner-only interactions, touch localization, collision extents, and the removal of allied invisibility effects.

## Verification boundary
Source checks prove JSON, owner filters, and geometry bounds are internally consistent. Android client testing remains necessary to confirm the touch-button presentation and actual in-world visibility and interaction.
