# Gravebound v2.42.1 — P1 Custom Grimoire Prototype

## Implemented

- Added a resource-pack JSON UI prototype that presents the Necromancer's Grimoire as a two-page book.
- Added a Gravebound title marker that routes only the Grimoire to the custom screen.
- Added a left-page player record and a right-page scrollable action/seal list.
- Reused the existing Grimoire item texture and vanilla book-page assets; no external UI framework or runtime dependency was added.
- Preserved the existing ActionFormData button order and callbacks for Profile, Handbook, Summoning, Legion Command, Soul Vault, School Mastery, Ritual Codex, Spell Codex, Lichdom and operator Administration.
- Added a Close the Grimoire action.
- Preserved the native ActionFormData fallback for cases where the UI resource-pack override is missing or disabled, and preserved native layout for all other menus.
- Added a dedicated static test suite and Android touch/navigation checklist.

## Not yet verified

- The custom layout has not been launched in Minecraft on Android. Rendering, scrolling, safe-area sizing, touch targets, close behavior and resource-pack override compatibility remain runtime gates.
- P1 is therefore **prototype implemented; runtime validation pending**, not complete.

## Version and data safety

- Behavior Pack and Resource Pack versions are aligned at 2.42.1.
- Existing pack UUIDs, gameplay identifiers, profile schema, entities, models, geometry, particles and item assets are retained.
- No player data migration or profile schema change was made.
