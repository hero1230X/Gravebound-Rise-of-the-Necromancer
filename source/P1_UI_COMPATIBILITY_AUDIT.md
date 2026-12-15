# P1 — Grimoire custom UI compatibility audit

## Current safe baseline

v2.42.1 deliberately has no `src/RP/ui/server_form.json` override. The Grimoire opens through the normal `@minecraft/server-ui` `ActionFormData` implementation. This avoids globally replacing the client's server-form screen while the custom implementation is being repaired.

## Confirmed cause of the v2.42.0 failure

The v2.42.0 override replaced `server_form.json` with a partial file. Its factory routed ActionForms to `gravebound_routed_long_form`, but that route embedded `@server_form.long_form` as a fallback without defining the native `long_form` control. The same replacement did not define the standard `custom_form` control or its generated controls. That breaks more than the Grimoire: the file is the shared renderer for server ActionForms and ModalForms across the add-on.

The previous two-page layout also used the built-in vanilla texture identifiers `textures/ui/book_back` and `textures/ui/book_spine`; those are real vanilla book UI assets, not files shipped by Gravebound. The failure is therefore not evidence that those two paths were invented or missing from the add-on.

## Required implementation before reintroducing the override

1. Pin the exact retail Bedrock client build used for acceptance testing.
2. Start from the matching Mojang `resource_pack/ui/server_form.json`, not a hand-written partial replacement or an unpinned community copy.
3. Preserve the complete native ActionForm and ModalForm factories, all dynamic button/label/header controls, and every custom-form control used by the client.
4. Route only the exact readable Grimoire title to the book panel. All other ActionForms must render the unmodified native long-form panel.
5. Keep the native custom-form path intact for every ModalForm.
6. Verify every texture reference against the target client's vanilla pack or Gravebound's actual asset tree.
7. Run structural tests, package integrity tests, then Android runtime tests for both Grimoire and unrelated ActionForm/ModalForm screens.
8. If any unrelated form breaks, remove the override and retain the native fallback.

## Current status

- v2.42.0 failure: source-level cause confirmed.
- v2.42.1 native fallback: source-level baseline confirmed.
- Custom book screen: not currently enabled.
- Retail Android rendering: not yet verified.
- Required input to pin the UI base: the exact Minecraft Bedrock version shown on the user's Settings > Profile/About screen.

## Source references

- Mojang official Bedrock samples: `resource_pack/ui/server_form.json`.
- Mojang official Bedrock samples: `resource_pack/ui/book_screen.json`, which references the vanilla book background, spine, page crease and page-edge textures.
- Bedrock Wiki, Modifying Server Forms: documents the shared `server_form_factory` routing and the need to preserve ActionForm and ModalForm routes.
