# Gravebound v2.42.8 — Bone Archer visual redesign pilot

## Implemented
- Rebuilt the Bone Archer Standard geometry as a standalone model rather than extending the old body with accessory cubes.
- Rebuilt Spectral, Royal, and Corrupted as six complete alternate body geometries: Ascendant and Exalted for each legacy.
- Gave each form its own silhouette and anatomy: spectral wing-fins and a soul-core; royal crown, broad plate armour and mantle; corrupted asymmetric mutations, spikes and a fractured archer weapon.
- Added four Bone Archer-specific 256×256 pixel-art material atlases and a transparent mask texture. The shared evolution atlases used by other undead were not changed.
- Added a Bone Archer-only render pipeline. `query.variant` continues selecting physical rank/doctrine geometry; `query.mark_variant` selects the independent visual evolution. The base mesh is hidden only while an evolved form is active, preventing two full bodies from rendering on top of one another.
- Preserved the Behavior Pack entity, its IDs, attributes, combat/AI, ownership, summoning, progression and evolution events. No Behavior Pack gameplay code was changed.
- Preserved the old rank/doctrine geometry definitions and texture files for the Bone Archer.

## Pilot scope
- This is a Bone Archer pilot, not a rollout to all 16 undead.
- The other 15 undead retain their previous rendering implementation until the Bone Archer design and Android rendering are accepted.
- The Standard mesh is the Bone Archer's default form. Evolution forms are full alternate meshes; they are not colour swaps or armour overlays on top of Standard.

## Validation boundary
- Static geometry/UV/reference checks, JSON parsing, PNG decoding, source tests and JavaScript syntax checks are run during packaging.
- The preview image is generated from the authored Bedrock geometry JSON. It is not an in-game screenshot.
- Minecraft Bedrock Android runtime rendering, animation playback, and player-side evolution switching have not been verified in this environment. They must be tested in Minecraft before calling this pilot player-tested.
