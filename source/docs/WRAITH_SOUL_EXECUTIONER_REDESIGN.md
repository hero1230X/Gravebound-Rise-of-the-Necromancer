# Wraith — Soul Executioner redesign

Status: visual prototype pass 1 committed to `feature/wraith-soul-executioner-redesign`.

## Approved direction
- Reference 2: armoured spectral executioner.
- Role: ranged infantry / spectral artillery.
- Primary attack concept: charged Soul Ray beam.
- Retain the Wraith's floating spectral silhouette and veil identity.
- Reduce the lantern motif; replace it with a recessed chest core.
- No exposed skeleton or generic skeletal knight treatment.

## Geometry pass 1
Updated `source/src/RP/models/entity/wraith.geo.json` default geometry:
- Replaced the lantern's dominant body mass with a compact armoured torso and recessed core.
- Reworked the face into a sealed, narrow-eyed executioner mask.
- Replaced claw shapes with a heavy asymmetric shoulder and casting gauntlet.
- Added mantle spines to create a sharper, more threatening silhouette.
- Removed the chain halo from the default model.
- Preserved the original entity identifier and existing animated bone names where practical.

## Not yet implemented
- Texture atlas repaint to match the new UV layout.
- Matching elite, champion, legendary and evolution geometry variants.
- Ranged AI / Soul Ray attack behavior and beam particles.
- Aim, charge, fire and recoil animations.
- Build validation and Android Bedrock runtime testing.

## Important
This is a geometry prototype, not a finished in-game redesign. Existing texture UVs have not yet been repainted, and the existing melee behavior remains unchanged until the ranged attack is implemented and tested safely.
