# v2.42.12 — Warbound Court expansion

Adds four fully registered undead archetypes: Dread Cavalier, Grave Lancer, Grave Arcanist and Soulweaver. Cavalry are single-entity mounted composites with horse/rider geometry and gallop/charge animation rigs; this keeps ownership and command handling unified. The caster corps adds an offensive homing-soulbolt unit and a passive legion support unit whose owned-unit pulse applies regeneration and protective wards.

Each new archetype has a dedicated model line, material atlas, four rank meshes, seven physically differentiated evolution meshes, individual animation IDs, client entity definition and behavior entity definition. Existing 16 identifiers are preserved.

Runtime caveat: geometry and scripts are statically validated and preview-rendered from the Bedrock geometry JSON. Android Minecraft rendering, animation playback, combat balance and pathfinding still require in-game testing.
