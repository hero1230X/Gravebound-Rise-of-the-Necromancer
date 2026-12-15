# Bone Archer visual pilot — Standard rebuild

## Design identity

The Standard Bone Archer is a **Gravebound Oathmark**: an ancient skeletal marksman whose skull is framed by a broken funerary hood and split antler crown. Its body is lean and ribbed, with asymmetrical iron shoulder armour, a torn wine-dark mantle, a back quiver and an ember reliquary set into the sternum. Its recurved bow is aligned to the extended left hand, with a forward-nocked arrow. The face has no villager-like nose or beak.

## Implementation

- `src/RP/models/entity/bone_archer.geo.json` — rebuilt Standard body mesh; 13 animation-compatible bones and 85 cubes.
- `src/RP/textures/entity/bone_archer_forms/standard.png` — new weathered 256×256 material atlas.
- Existing evolution forms, rank/doctrine aliases, identifiers, animation names, and Behaviour Pack gameplay are retained.

## Acceptance gate

1. Import the pack in Minecraft Bedrock Android and summon a Standard Bone Archer.
2. Inspect the face, shoulder seams, bow grip, arrow direction and silhouette at normal gameplay distance.
3. Watch the model during idle, movement, attack and hurt; check specifically for flicker or detached parts.
4. Test Spectral, Royal and Corrupted separately; they remain a later design pass and must not be called approved by this Standard rebuild.
5. Check Content Log for geometry, texture, material and Molang errors.

A geometry preview is not proof of Bedrock rendering. No in-game or Android validation is claimed until the player completes these checks.
