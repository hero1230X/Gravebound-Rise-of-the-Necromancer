# Death Knight — rank aura implementation

The Death Knight keeps its mounted executioner identity: an armoured spectral rider on a grave-barded warhorse, with the scythe as its signature weapon. This pass adds rank-readable effects without changing its combat stats, mount silhouette, or evolution progression.

- Standard and Elite: no persistent aura.
- Champion (including Ravager/Oathbreaker variants): restrained soul motes emitted at the executioner mask locator.
- Legendary (including Ravager/Oathbreaker variants): sparse violet wraith-flame wisps emitted at the scythe locator.
- All eight rank meshes expose the two stable locators so the effect stays attached through rank/doctrine geometry swaps.
- Particle rates and sizes are intentionally modest for Bedrock mobile performance.

The existing four rank meshes, doctrine geometry, seven evolution overlays, melee behavior, and horse/rider animations are preserved. Static validation cannot confirm locator placement or mobile rendering; verify those in Minecraft Android.
