#!/usr/bin/env python3
"""Repair Bedrock client animation selectors and bump the recovery release."""
from __future__ import annotations
import json
from pathlib import Path

VERSION = [2, 42, 24]

def apply(root: Path) -> dict:
    rp = root / "src" / "RP"
    changed = []
    for path in sorted((rp / "entity").glob("*.entity.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        desc = data.get("minecraft:client_entity", {}).get("description", {})
        animate = desc.get("scripts", {}).get("animate", [])
        for entry in animate:
            for state, condition in list(entry.items()):
                if not isinstance(condition, str):
                    continue
                condition = condition.replace(
                    "query.modified_move_speed <= 0.02 && query.attack_time <= 0.0",
                    "query.modified_move_speed <= 0.02 && query.is_attacking == 0.0",
                )
                condition = condition.replace(
                    "query.modified_move_speed > 0.02 && query.attack_time <= 0.0",
                    "query.modified_move_speed > 0.02 && query.is_attacking == 0.0",
                )
                condition = condition.replace("query.attack_time > 0.0", "query.is_attacking")
                if "query.attack_time" in condition:
                    raise ValueError(f"Unconverted attack_time selector in {path}: {condition}")
                entry[state] = condition
        path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        changed.append(path.name)

    bp = root / "src" / "BP"
    for pack in (bp, rp):
        path = pack / "manifest.json"
        manifest = json.loads(path.read_text(encoding="utf-8"))
        manifest["header"]["version"] = VERSION
        for module in manifest.get("modules", []):
            if "version" in module:
                module["version"] = VERSION
        path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    bm = json.loads((bp / "manifest.json").read_text(encoding="utf-8"))
    rm = json.loads((rp / "manifest.json").read_text(encoding="utf-8"))
    for dep in bm.get("dependencies", []):
        if dep.get("uuid") == rm["header"]["uuid"]:
            dep["version"] = VERSION
    (bp / "manifest.json").write_text(json.dumps(bm, indent=2) + "\n", encoding="utf-8")
    return {"version": VERSION, "client_entities_repaired": len(changed), "files": changed}

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    args = parser.parse_args()
    result = apply(args.root)
    print(f"Prepared v2.42.24: repaired {result['client_entities_repaired']} client entity animation selectors.")
