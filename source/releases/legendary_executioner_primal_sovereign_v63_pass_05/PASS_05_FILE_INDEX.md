# Pass 05 file index and package hashes

## Deliverables
- `Primal_Sovereign_v63_Pass_05.mcaddon` — installable BP+RP archive.
- `Primal_Sovereign_v63_Pass_05_BP.mcpack` — behavior pack.
- `Primal_Sovereign_v63_Pass_05_RP.mcpack` — resource pack.
- `Primal_Sovereign_v63_Pass_05_Source.zip` — cleaned source tree, assets, manifests, README, static audit and nested Pass 05 packs. Stale Pass 04 archives/audit removed.
- `SHA256_MANIFEST.json` — hashes for all files inside the cleaned source ZIP.
- `RELEASE_RECHECK.md` — notes on the independent release-integrity recheck.

## Important source members
- `Resource_Pack/animations/primal_sovereign.animation.json` — reveal + presence loop.
- `Resource_Pack/animations/primal_sovereign_greatblade.animation.json` — soul-channel pulse.
- `Resource_Pack/animation_controllers/primal_sovereign.animation_controllers.json` — reveal-to-presence and arcane effect controllers.
- `Resource_Pack/entity/primal_sovereign_legendary_preview.entity.json` — client entity animation and particle wiring.
- `Resource_Pack/models/entity/primal_sovereign/primal_sovereign.geo.json` — approved body plus three non-rendering rightItem locators.
- `Resource_Pack/models/entity/equipment/primal_sovereign/greatblade.geo.json` — separate Greatblade attachable geometry.
- `Resource_Pack/particles/` — bounded particle definitions.
- `Resource_Pack/textures/particle/gravebound/sovereign_blade_streak.png` — new blade-wisp sprite.

## SHA-256
- MCADDON: `3eb8dce73328202bdf0ea41b8b38386d5f35dc5d50a1df78081cf940bb578666`
- BP MCPACK: `57d4920484a549cdb0c7b0c916380ce9df3187cc60747c47406b17fbafbbca50`
- RP MCPACK: `38e692f9b138cb5df29863838c1367e0dfd46056946d4e8aa091307bb18f80e4`
- Cleaned source ZIP: `3d55b800e682ca23bc7d47e2c8b8a7fd80160caece2d9d9da1bf4679bf36ca20`

## Verification boundary
24 independent grouped static release-integrity checks passed, 0 failed. This includes archive CRC, JSON parsing, manifest/dependency/identifier closure, body and weapon geometry counts, copied host rig and rightItem anchor, animation and particle alias/locator closure, and removal of stale Pass 04 files from the source archive.

Minecraft runtime and Blockbench GUI import remain untested. Do not interpret this static recheck as visual or runtime approval.
