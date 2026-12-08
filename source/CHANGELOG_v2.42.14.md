# Gravebound v2.42.14 — Low-tier undead remodel, batch 1

## Remodelled species
- Skeletal Thrall: rebuilt as humanoid armoured infantry with a distinct skull, cuirass, split tabard and soul reliquary.
- Crypt Stalker: rebuilt as a low, elongated six-limbed predator with plated carapace, split mandible and dorsal spines.
- Crypt Guardian: rebuilt as a broad plated quadruped with a ram-skull profile, shell-keel armour and mace-like tail.

## Visual coverage
- New standard, elite, champion and legendary models for all three species.
- Seven evolution geometry forms per species: standard, spectral/royal/corrupted ascendant and spectral/royal/corrupted exalted.
- Four dedicated 256x256 material atlases per species.
- Existing entity identifiers, behavior files, animation identifiers and command systems retained.
- Existing champion/legendary doctrine aliases resolve to the rebuilt rank models.

## Validation
- 46 Python tests passed.
- Resource and behavior JSON parsed.
- Geometry identifiers unique and client references resolved.
- Custom texture atlases decoded.
- Existing animation bone names preserved in evolution models.
- No Minecraft Android runtime test has been performed. Geometry preview is not an in-game render.
