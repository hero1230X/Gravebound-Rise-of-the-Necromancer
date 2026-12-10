# Gravebound release gate

The release gate is deliberately stricter than JSON parsing. It is run against prepared source and again against the final .mcaddon bytes.

## What blocks a release

- Invalid JSON, missing pack roots, malformed manifests, UUID collisions, dependency mismatches, missing script entry points, or mismatched BP/RP entity identifiers.
- A missing or stale startup log version; the startup banner must exactly match the BP/RP manifest release version.
- Molang query names outside the reviewed Bedrock allowlist, or queries used outside their supported content context. New queries require a documented Bedrock-version reference and a negative/positive regression test.
- Missing or duplicate geometry, animation, animation-controller or render-controller identifiers; invalid bone sizes, missing parents or parent cycles.
- Any animation alias that animates fewer than 40% of its target bones (with a minimum of two, where available) in any geometry form available to that entity.
- Missing texture, geometry, animation or render-controller references; render-controller aliases that do not resolve; array expressions whose clamped index can exceed the array.
- Corrupt PNGs, malformed registered .lang files, unsafe pack paths, duplicate/case-colliding archive paths, symlinks, encrypted ZIP entries, suspicious compression ratios or archive size limits.
- Any failed Mojang Creator Tools validation, source test, JavaScript syntax check, behavior regression test or final archive audit.
- Any new Mojang Creator Tools warning not present in the reviewed warning baseline. The baseline is exact and version-controlled: boss attack damage above 50 in five named boss files, 28 currently unused legacy texture files, and the current texture-memory advisory ceiling. Any new path, damage value, warning category or memory increase blocks release.

## Reviewed warning baseline

- Boss damage warnings are accepted only for the listed boss entity files and exact reviewed damage values; changing them requires review of the gameplay balance.
- Unlinked texture warnings are accepted only for exact legacy file paths. No new unreferenced asset is silently accepted.
- Texture-memory warnings are retained as performance advisories and capped by the baseline. They are not proof of Android compatibility; reducing this footprint remains a separate optimization task.
- Texture atlas entries must use schema-compliant arrays, and every atlas path must resolve to a real PNG.

## Molang policy

The allowlist is intentionally small and contextual. At present:
- query.anim_time is allowed in animation files.
- query.hurt_time and query.modified_move_speed are allowed in client entity definitions.
- query.variant and query.mark_variant are allowed in render controllers.
- Attack progress uses the Bedrock-supported variable.attack_time; unsupported attack-state queries are not allowed.

Do not add a query merely because another add-on uses it. Verify it against the target Bedrock version and the exact file context first.

## Independent validation

Mojang's @minecraft/creator-tools CLI is run in CI against a staged folder containing both packs. The custom gate remains in place because project-specific invariants (especially all-form animation compatibility and Gravebound's entity/render-controller mapping) need stronger checks than generic schema validation.

## What automation cannot prove

A successful static release gate cannot prove that the Bedrock renderer will display every model or that every game mechanic behaves correctly on Android. Keep a target-version in-game smoke test and inspect the Content Log after importing the exact artifact. Record the tested Bedrock version and device separately from CI status.
