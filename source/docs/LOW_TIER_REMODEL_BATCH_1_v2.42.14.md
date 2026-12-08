# Low-tier undead remodel — Batch 1

This batch begins the full roster remodel from the lowest-ranked units upward. Bone Archer remains the approved visual benchmark from the previous work.

## Design direction
The three silhouettes deliberately do not share one body plan:
- Skeletal Thrall: upright infantry, dark iron cuirass, split funerary tabard and exposed skull.
- Crypt Stalker: low six-limbed hunter, long carapace, split jaw and spined back.
- Crypt Guardian: broad quadruped, heavy layered shell, forward ram-skull and counterweight tail.

Bone is used as anatomy and armour detail rather than covering every surface. Dark iron, worn cloth/leather and restrained soul-light carry the visual identity.

## Files changed
- `src/RP/models/entity/` — base, rank and seven evolution geometry forms for each of the three species.
- `src/RP/textures/entity/remodel_low_tier/` — 12 dedicated material atlases.
- `src/RP/entity/` — geometry and texture bindings updated.
- `tests/test_visual_evolution_models.py` — recognizes these three as standalone remodeled model lines.

Behavior Pack entity definitions and combat logic were not changed in this batch.

## Acceptance gate
Import into a copy of a Minecraft Bedrock Android world. Test standard, elite, champion, legendary and all seven evolution forms. Check idle, movement, attack and hurt animations; confirm no missing geometry or textures in Content Log. Do not treat the geometry preview as proof of runtime rendering.
