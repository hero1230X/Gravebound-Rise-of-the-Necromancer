# Gravebound v2.41.0 — mobile UI check

Use this checklist after importing the add-on into a test world with both packs active.

- Open the Necromancer's Grimoire: confirm the Grimoire section heading and contextual icons appear.
- Open the Dossier, War Table, Soul Vault, Ritual Chamber, Arcanum and Bone Forge: confirm each has its own section identity.
- Scroll a long menu on a narrow phone screen: confirm all options remain reachable and text does not cover controls.
- Open a menu with explicitly supplied icons and one without them: confirm existing icons remain and missing icons are filled contextually.
- Back out of several nested pages: confirm navigation and selected actions still work.
- Open vanilla inventory, pause and settings screens: confirm they are unchanged.
- Repeat with split-screen / multiplayer only if those modes are part of the intended release test.

Static packaging and source tests do not replace this in-game check.


## v2.42.1 — P1 custom Grimoire prototype (Android test required)

- Activate both v2.42.1 packs and confirm the Grimoire opens as a two-page book rather than the ordinary vertical form.
- Confirm the left page shows the correct player name, epithet, rank, XP, mana, ritual tier and loaded legion counts.
- Confirm the Grimoire seal and book-page frame render without missing textures.
- Scroll the right-page seals list from top to bottom; confirm every option is reachable on the phone screen.
- Tap each core action once: Dossier, Handbook, Summon Legion, Legion Command, Soul Vault, School Mastery, Ritual Codex, Spell Codex and Lichdom. Confirm each existing menu opens and returns to the Grimoire correctly.
- For an operator account, confirm Administration appears and opens correctly; for a normal account, confirm it is absent.
- Tap Close the Grimoire and confirm the screen closes cleanly.
- Open a non-Gravebound ActionFormData menu and a vanilla settings/inventory screen; confirm neither is changed by the custom layout.
- Temporarily disable the Gravebound Resource Pack in a separate test world and confirm the Grimoire still opens as a standard native form with all actions available.
- Check at phone portrait orientation and any alternate orientation used; report clipped text, tiny targets, unresponsive taps, or scroll issues.

Static JSON validation does not prove that the retail Android client accepts the UI override. Do not mark P1 complete until this checklist is tested in Minecraft.
