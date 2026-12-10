# P1 — Grimoire UI correction, v2.42.1

## Defect found
The v2.42.0 resource pack replaced `ui/server_form.json` with an incomplete definition. The factory referenced a native `server_form.long_form` fallback that was not defined in the replacement, and the replacement omitted the native `custom_form` implementation. The custom title marker attempted to route `ActionFormData` into this incomplete screen. The two-page UI also relied on the client vanilla book textures, but the faulty screen override prevented a reliable render.

## Correction
- Removed the incomplete `src/RP/ui/server_form.json` override so Minecraft uses its own complete native server-form implementation.
- Replaced the hidden routing marker with the readable title `✦ GRIMOIRE OF THE GRAVE ✦`.
- Preserved all existing Grimoire button labels, icons, selection indexes, callbacks, and fallback handling.
- Left every other gameplay system unchanged.

## Important status
This restores a usable native Grimoire menu; it does **not** deliver the two-page custom book. P1 remains open. A new custom UI must be built against a complete, version-matched Bedrock server-form definition and validated in the target Android client before being called complete.

## Validation boundary
Static tests and package integrity checks are included. Minecraft runtime and Android testing have not been performed by the build process.
