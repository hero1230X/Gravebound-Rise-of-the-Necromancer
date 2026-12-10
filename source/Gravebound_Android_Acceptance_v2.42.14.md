# Gravebound v2.42.14 — Android acceptance checklist

Test in a COPY of the world, with v2.42.14 Behavior and Resource Packs enabled together.

## Summoning
- [ ] Summon `gravebound:skeletal_thrall`
- [ ] Summon `gravebound:crypt_stalker`
- [ ] Summon `gravebound:crypt_guardian`
- [ ] Confirm each is visible, targetable, owned and follows the player.

## Visuals
- [ ] Inspect standard, elite, champion and legendary forms.
- [ ] Inspect standard, spectral ascendant, royal ascendant, corrupted ascendant, spectral exalted, royal exalted and corrupted exalted.
- [ ] Confirm textures load and no geometry flicker occurs.
- [ ] Confirm faces, armour and silhouettes remain readable at normal gameplay distance.

## Animation and behavior
- [ ] Watch idle, movement, attack and hurt animations.
- [ ] Confirm no body parts detach or freeze.
- [ ] Confirm the Stalker and Guardian retain their expected creature movement.
- [ ] Confirm Thrall remains upright infantry and does not use quadruped movement.

## Content Log
- [ ] No missing geometry identifiers.
- [ ] No missing texture/material references.
- [ ] No animation bone errors.
- [ ] No Molang errors.

Static validation passed; these runtime checks remain unperformed until tested in Minecraft Android.
