# Bone Archer — Revenant Rank and Evolution Line (v2.42.29)

## Core identity
The Bone Archer is an armoured revenant marksman, not a bare skeleton. Its primary materials are grave charcoal, black iron, violet steel, mourning cloth and dark leather. Soul violet is a restrained reliquary and rune accent; antique bronze appears as small hardware. Bone is limited to mask details and edge inlays.

The Standard mesh establishes the identity: hooded war-mask, asymmetric shoulder armour, mourning mantle, sternum reliquary, back quiver and recurved oathbow. The bow stave, string and drawn arrow are children of the bow arm so the weapon follows the archer through its movement and attack poses.

## Rank line
- **Standard:** the base armoured marksman.
- **Elite:** reinforced pauldron and bracer, elevated helm crest and capped quiver.
- **Champion:** broader asymmetric shoulder guards, raised crown, reliquary chest crest, mantle spurs and reinforced bow limbs.
- **Legendary:** taller multi-pronged crown, layered cuirass, expanded shoulder armour, plated mantle guards, rune-treated bow and guarded quiver.

Rank changes are structural. The material atlas and faction palette remain consistent across all four ranks; rank is not represented by a simple colour swap.

## Doctrine equipment
Champion and Legendary Soul Sniper forms receive a dedicated bow sight and reinforced stock. Champion and Legendary Bone Ballista forms receive a heavier yoke, cross-rail and mechanical bracing. These are separate geometry assets rather than aliases to the generic rank mesh.

## Personal evolution
Seven independent meshes remain: Standard, Spectral Ascendant, Royal Ascendant, Corrupted Ascendant, Spectral Exalted, Royal Exalted and Corrupted Exalted. Spectral keeps its cyan soul-wings and halo; Royal keeps its regalia and banner; Corrupted keeps its asymmetrical rift growth and crimson fissures. Exalted forms expand those silhouettes. Evolution remains driven by query.mark_variant, independent of rank/doctrine selection on query.variant.

## Rig and validation
All rank and evolution forms share the armoured-revenant core rig and 256x256 atlas. The obsolete lattice/beak/hook/stilt/bow-frame rig is removed from Bone Archer rank meshes and animation tracks.

Source tests cover rank meshes, seven evolution signatures, alias resolution, bow parenting and animation-bone coverage. Static geometry and package validation cannot prove Bedrock runtime rendering. Bow grip/string alignment, animation playback, in-game visibility and Android performance still require Minecraft Android testing.
