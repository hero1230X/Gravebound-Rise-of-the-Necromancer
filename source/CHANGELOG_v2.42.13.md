# v2.42.13 — The Sepulchral Host

Adds the second four-unit expansion: Soul Reaver, Crypt Chariot, Plague Hierophant and Archlich.

- Soul Reaver: distinct mounted executioner rig with hooked scythe, skeletal barding, hanging soul reliquary and weakened-prey hunting pulse.
- Crypt Chariot: one composite siege entity with two spectral draft steeds, a coffin-armoured carriage, spoked wheels, driver, war banner and mounted necrotic ballista.
- Plague Hierophant: asymmetric plague-priest silhouette with a beaked death mask, bell mantle, animated censer chain and plague standard; applies poison, weakness and slowing.
- Archlich: sovereign floating mage with a four-arm silhouette, tall crown, orbiting soul crystals and area void magic; uses flight navigation and ranged attack behavior.

Each has its own behavior/client entity, four material atlases, four rank models, seven physically differentiated evolution models, dedicated animations, summon recipe/cost registration, ownership/follow integration, role classification, formation dimensions, and localization. Existing entity IDs are retained.

All new magic/impact effects reuse particle identifiers already shipped by the Resource Pack. Runtime caveat: the geometry preview is not the Bedrock renderer; in-game AI, projectiles, flight paths, chariot wheel animation, mount gait, balance and Android rendering still need user testing.
