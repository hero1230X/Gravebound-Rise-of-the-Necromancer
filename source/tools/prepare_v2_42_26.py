#!/usr/bin/env python3
"""Bump the repaired security release to v2.42.26 without changing gameplay."""
from __future__ import annotations
import json
from pathlib import Path

VERSION = [2, 42, 26]


def apply(root: Path) -> dict:
    bp = root / "src" / "BP"
    rp = root / "src" / "RP"
    manifests = {}
    for pack in (bp, rp):
        path = pack / "manifest.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["header"]["version"] = VERSION
        for module in data.get("modules", []):
            if "version" in module:
                module["version"] = VERSION
        path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        manifests[pack] = data
    bp_manifest = manifests[bp]
    rp_manifest = manifests[rp]
    matches = 0
    for dependency in bp_manifest.get("dependencies", []):
        if dependency.get("uuid") == rp_manifest["header"]["uuid"]:
            dependency["version"] = VERSION
            matches += 1
    if matches != 1:
        raise ValueError(f"Expected exactly one BP dependency on the RP UUID; found {matches}")
    (bp / "manifest.json").write_text(json.dumps(bp_manifest, indent=2) + "\n", encoding="utf-8")

    main_js = bp / "scripts" / "main.js"
    source = main_js.read_text(encoding="utf-8")
    old_banner = "Rise of the Necromancer v2.42.24 initialized."
    new_banner = "Rise of the Necromancer v2.42.26 initialized."
    if old_banner in source:
        source = source.replace(old_banner, new_banner, 1)
    elif new_banner not in source and "Rise of the Necromancer v2.42.27 initialized." not in source and "Rise of the Necromancer v2.42.28 initialized." not in source:
        raise ValueError("Startup banner does not match the expected prior or current release")
    main_js.write_text(source, encoding="utf-8")
    return {"version": VERSION, "rp_dependency_matches": matches, "startup_banner": new_banner}


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    args = parser.parse_args()
    result = apply(args.root)
    print(f"Prepared v2.42.26: manifests, RP dependency and startup banner aligned.")
