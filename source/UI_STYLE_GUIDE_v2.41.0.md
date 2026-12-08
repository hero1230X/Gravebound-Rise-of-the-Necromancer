# Gravebound interface style guide

## Visual identity

Gravebound uses a restrained necromantic palette in Minecraft formatting: deep violet for the Veil and occult knowledge, pale lavender for identity, soul-blue for essence, ash-grey for secondary text and warm bone/amber accents for rites and forging. The presentation should remain legible on narrow mobile screens.

## Menu families

| Family | Purpose | Existing icon seal | Voice |
|---|---|---|---|
| The Grimoire | Entry point, handbook and reference | Necromancer's Grimoire | Knowledge and instruction |
| The Dossier | Player identity, ascension and legacy | Lich Crown | Personal record |
| The War Table | Legion, squads, Generals and orders | Warrior Soul | Tactical and authoritative |
| The Soul Vault | Soul reserves, imprints and mutations | Sovereign Soul | Archive and accounting |
| The Ritual Chamber | Summoning, altars and soulcraft | Soul Crucible | Ceremonial and exact about costs |
| The Arcanum | Schools and spells | Arcane Soul | Scholarly and precise |
| The Bone Forge | Unit evolution and doctrine | Bone Forge | Craft and transformation |
| The Sepulchre | Crypts, graveworks and relics | Grave Key | Exploration and warning |
| The Veil | Administration and target decrees | Architect's Sigil | Explicit and controlled |

## Interaction rules

- Every option should have an icon that communicates its function, not a repeated decorative icon.
- Resource costs and irreversible consequences must remain explicit before the player confirms an action.
- Back and return actions consistently use the Grimoire seal.
- Themed copy must never obscure mechanics or make requirements harder to understand.
- Preserve existing navigation and selection handlers when changing presentation.

## P1 Grimoire prototype — v2.42.1

The Grimoire is the first bespoke screen prototype. It uses the resource-pack JSON UI override for Bedrock's existing `server_form` screen and retains `ActionFormData` as the input and callback transport. A unique title marker routes only the Grimoire to the custom layout; all other action forms continue through Bedrock's native layout.

The prototype uses the vanilla open-book background and spine textures, the existing Gravebound Grimoire item seal, a player/status record on the left page, and a scrollable seal list on the right page. The scroll list uses the native `button.form_button_click` binding, so selections still reach the existing script handlers. The title marker is deliberately hidden by formatting codes in the normal fallback form.

This is a compatibility-sensitive UI hook, not a fully isolated screen API. It must be tested in the target retail Android client for pack loading, layout dimensions, scrolling, touch targets, screen close behavior, and menu navigation. If the resource-pack UI override is absent, the same Grimoire actions remain available through the native ActionFormData fallback.

The remaining menu families are not converted yet. P1 is complete only after the Grimoire screen passes the Android runtime checklist.
