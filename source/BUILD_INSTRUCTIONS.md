# Gravebound v2.42.31 build and validation

Run commands from this `source/` directory. Requirements: Python 3.11+, Node.js 22+, pytest 8.3.5 and Pillow 11.1.0.

Install the test dependencies:

```sh
python -m pip install pytest==8.3.5 pillow==11.1.0
```

## Static validation

Run the source checks before attempting any Minecraft import:

```sh
node --check src/BP/scripts/main.js
python -m pytest -q
node tests/test_ai_targeting.js
node tests/test_squad_coordination.js
node tests/test_legion_spawn_geometry.js
node tests/test_legion_follow_behavior.js
python tools/release_gate.py --root . --version 2.42.31
```

The release gate checks pack manifests and dependencies, entity pairing, Molang usage, geometry and animation links, texture assets, localization, audio references and safe paths. CI additionally runs Mojang Creator Tools against staged packs and audits the final archive.

## Packaging and Android acceptance

Build the Android-importable add-on only after every roster entry has its new geometry, texture, animation and client render mapping:

```sh
python tools/package_mcaddon.py
```

The packager deliberately fails closed when any client entity lacks rebuilt geometry or a render controller. **The current `rebuild/all-models-reset` branch is not package-ready:** Bone Guard is the only creature whose new model line is currently mapped. Do not attempt Minecraft or Android testing yet.

After the complete roster passes the static suite, release gate, Creator Tools validation and package archive checks, import that exact artifact into Minecraft on Android. Inspect the Content Log and record the tested Bedrock version and device. Static validation alone does not certify runtime rendering, animation, combat or Android compatibility.
