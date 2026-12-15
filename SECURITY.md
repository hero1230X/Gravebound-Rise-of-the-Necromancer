# Security and release validation

Gravebound uses a fail-closed release pipeline. A package is not releasable unless both CI workflows pass and the final .mcaddon archive passes its own audit.

## Release gates

1. Mojang Minecraft Creator Tools validates the staged Behavior Pack and Resource Pack against Mojang's Bedrock content rules and schemas.
2. The Gravebound semantic gate validates the exact query allowlist and file contexts, pack manifests and UUIDs, BP/RP entity parity, geometry/bone graphs, every animation against every geometry form, render-controller aliases and array bounds, texture integrity, localization, and referenced files.
3. The regression suite runs Python source tests, JavaScript syntax checks for every script, and targeting, squad, spawn and follow behavior tests.
4. The final archive audit reopens the built .mcaddon, validates ZIP paths and members, re-runs pack integrity and semantic checks against the bytes that will actually ship, and records a SHA-256 digest.

CI actions are pinned to reviewed commit SHAs, checkout credentials are not persisted, workflow token permissions are read-only, and Python validation dependencies are version-pinned.

## Reporting a security issue

Do not publish exploitable vulnerabilities or private credentials in public issues. Use GitHub's private vulnerability reporting for this repository where available.

## Runtime boundary

Static validators cannot execute the Minecraft Bedrock renderer, simulate all Script API behavior, or prove that a model appears correctly on every device. A release candidate still needs an in-game smoke test on the target Bedrock version, with Content Log errors reviewed. CI success means all automated checks passed; it does not mean Android runtime rendering has been certified.
