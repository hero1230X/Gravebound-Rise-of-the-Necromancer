# Dread Cavalier — rank effects

The Dread Cavalier remains a single composite horse-and-rider entity. This pass adds rank-specific visual effects without changing its entity identifier, combat values, AI, doctrine events, four rank meshes, or seven evolution meshes.

## Rank presentation

- **Standard:** no persistent aura.
- **Elite:** no persistent aura.
- **Champion:** restrained soul-violet motes at the lance tip, emphasizing the unit's shock-cavalry role.
- **Legendary:** a denser but performance-conscious spectral wake behind the destrier.

Champion selectors cover variant values 2, 10, and 11. Legendary selectors cover 3, 30, and 31. The effects reuse the existing Soul Mote and Wraith Flame particle textures.

Stable locators are included in all four rank geometries and all seven evolution geometries so the particle events remain resolvable across the complete model set.

## Validation boundary

Source tests verify particle identifiers, aliases, rank selectors, animation events, and locator presence. Static CI/package checks cannot verify in-client particle placement, animation timing, or mobile rendering. Those require Minecraft Bedrock Android runtime testing.
