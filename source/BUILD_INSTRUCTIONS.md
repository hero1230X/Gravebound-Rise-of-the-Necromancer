# Gravebound v2.42.8 build instructions

Requirements: Python 3, Pillow, pytest, and Node.js. Run commands from this source directory.

1. Run `node --check src/BP/scripts/main.js`.
2. Run `pytest -q`.
3. Run `node tests/test_ai_targeting.js` and `node tests/test_squad_coordination.js`.
4. Run `python tools/audit_v2_42_8.py` to validate geometry, texture, aliases, animation references, and manifests.
5. Run `python tools/package_v2_42_8.py` to build the Behavior Pack, Resource Pack, combined `.mcaddon`, source archive, checksums, and validation report.

To regenerate the Bone Archer pilot meshes and preview, run `python tools/build_bone_archer_pilot.py` followed by `python tools/render_bone_archer_pilot.py`, then run the audit and package steps again.

The build checks source and package integrity. It cannot launch Minecraft or certify Android runtime behaviour. Follow `docs/BONE_ARCHER_VISUAL_PILOT.md` for the required player-side test before rollout.
