# Gravebound v2.42.15 build and validation

Run commands from this `source/` directory. Requirements: Python 3, Node.js 20+, pytest and Pillow.

Install Python test dependencies:

```sh
python -m pip install pytest pillow
```

Run the static validation suite:

```sh
node --check src/BP/scripts/main.js
python -m pytest -q
node tests/test_ai_targeting.js
node tests/test_squad_coordination.js
node tests/test_legion_spawn_geometry.js
```

The source-validation GitHub Actions workflow runs these checks automatically when source files are pushed to `main`.

**Packaging:** build the Android add-on with `python tools/package_mcaddon.py`. This version-aligned packager checks both manifests, their UUID dependency, all pack JSON, client entity texture and geometry references, the script entry point, and the final ZIP.

**Visual warning:** `remodel_low_tier_batch.py` produces the superseded/rejected first-pass Thrall, Stalker and Guardian models. Do not run it as a release build. See `docs/LOW_TIER_REMODEL_BATCH_1_v2.42.14.md` for the approved redesign targets and current gaps.

Static checks do not launch Minecraft or certify Android runtime behaviour. Use `Gravebound_Android_Acceptance_v2.42.14.md` in a copied world to verify entity visibility, ownership, follow, targeting, animations, particles and Content Log output.
