# Gravebound v2.42.7 — visual evolution system

## Implemented
- Restored physical Base/Elite/Champion/Legendary geometry and texture selection using render-controller arrays.
- Re-enabled the twelve Champion and twelve Legendary doctrine appearance slots; existing entity-specific geometry aliases remain intact.
- Added a second, independent evolution render pass driven by `minecraft:mark_variant`.
- Added three visual legacies for every custom undead: Spectral (Soulweaver), Royal (Bastion), and Corrupted (Reaver).
- Added distinct Ascendant and Exalted geometry for all 16 undead (96 evolved forms plus 16 species-fitted Standard armour overlays).
- Added shared pixel-art armour atlases for each style; no alpha-only or emissive-material dependency is used.
- Preserved physical rank/doctrine `minecraft:variant`, entity identifiers, combat stats, AI, owner binding, evolution costs, and profile schema.
- Added full PNG decoding validation for every resource-pack texture.
- Applied the Standard palette polish to the existing entity atlases: clearer blackened steel, bone retained, blue/cyan soul accents shifted to amethyst; orange/green species signatures preserved.
- Personal Evolution menu now identifies the visual form before the player commits to a permanent legacy.

## Visual mapping
- Standard: default dark-steel/amethyst armour for all 16 species; all undead start here and retain it through the first Awakened stage.
- Soulweaver: Spectral Ascendant → Spectral Exalted.
- Bastion: Royal Ascendant → Royal Exalted.
- Reaver: Corrupted Ascendant → Corrupted Exalted.

## Validation boundary
Static validation checks JSON syntax, all 16 entity/client-entity pairings, render-controller arrays, geometry IDs, texture paths, UV bounds, and existing automated AI/UI/source tests. Minecraft Android rendering has not been executed in this build environment and must be verified in the retail client.
