# Gravebound v2.42.4 — default-only rendering diagnostic

- Removed `query.variant` and all Molang expressions from the shared undead render controller.
- Every custom undead now renders using the client entity's registered `Geometry.default`, `Texture.default`, and `Material.default` aliases.
- Rank/doctrine geometry and texture assets remain in the pack but are intentionally not selected by this diagnostic baseline.
- This isolates variant selection as a possible source of invisible models. Android runtime rendering remains unverified.
- Spell particle emitters are unchanged; they require separate in-client validation.
