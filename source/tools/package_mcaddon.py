#!/usr/bin/env python3
"""Audit and package Gravebound's Behavior + Resource Packs as one .mcaddon."""
from __future__ import annotations
import json, pathlib, zipfile, hashlib, sys
from prepare_v2_42_17 import apply as apply_v217_fixes
from prepare_v2_42_18 import apply as apply_v218_fixes
from prepare_v2_42_21 import apply as apply_v221_fixes
from prepare_v2_42_23 import apply as apply_v223_fixes
from prepare_v2_42_24 import apply as apply_v224_fixes
from prepare_v2_42_25 import apply as apply_v225_fixes
from prepare_v2_42_26 import apply as apply_v226_fixes
from prepare_v2_42_27 import apply as apply_v227_fixes
from prepare_v2_42_28 import apply as apply_v228_fixes
from prepare_v2_42_30 import apply as apply_v230_fixes
from prepare_v2_42_31 import apply as apply_v231_fixes
from paint_thrall_texture_atlas import paint as paint_thrall_texture_atlases
from optimize_resource_textures import optimize_resource_textures

ROOT = pathlib.Path(__file__).resolve().parents[1]
BP = ROOT / "src" / "BP"
RP = ROOT / "src" / "RP"
OUT = ROOT / "dist" / "Gravebound_Rise_of_the_Necromancer_v2.42.31.mcaddon"
EXPECTED = (2, 42, 31)

def load(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise SystemExit(f"INVALID JSON: {path.relative_to(ROOT)}: {exc}")

def check_pack(pack, kind):
    manifest_path = pack / "manifest.json"
    if not manifest_path.is_file():
        raise SystemExit(f"Missing manifest: {manifest_path}")
    m = load(manifest_path)
    version = tuple(m["header"]["version"])
    if version != EXPECTED:
        raise SystemExit(f"{kind} version mismatch: {version}, expected {EXPECTED}")
    module_types = {x["type"] for x in m["modules"]}
    required = {"data", "script"} if kind == "BP" else {"resources"}
    if not required.issubset(module_types):
        raise SystemExit(f"{kind} modules missing: {required-module_types}")
    uuids = [m["header"]["uuid"]] + [x["uuid"] for x in m["modules"]]
    if len(uuids) != len(set(uuids)):
        raise SystemExit(f"Duplicate UUID within {kind} manifest")
    return m

PREPARERS = (
    apply_v217_fixes,
    apply_v218_fixes,
    apply_v221_fixes,
    apply_v223_fixes,
    apply_v224_fixes,
    apply_v225_fixes,
    apply_v226_fixes,
    apply_v227_fixes,
    apply_v228_fixes,
    apply_v230_fixes,
    apply_v231_fixes,
)


def source_is_prepared(root: pathlib.Path) -> bool:
    """Return True only when both packs, their dependency and startup banner are current."""
    try:
        bp_manifest = json.loads((root / "src" / "BP" / "manifest.json").read_text(encoding="utf-8"))
        rp_manifest = json.loads((root / "src" / "RP" / "manifest.json").read_text(encoding="utf-8"))
        version = list(EXPECTED)
        if bp_manifest.get("header", {}).get("version") != version:
            return False
        if rp_manifest.get("header", {}).get("version") != version:
            return False
        rp_uuid = rp_manifest["header"]["uuid"]
        matches = [
            dep for dep in bp_manifest.get("dependencies", [])
            if dep.get("uuid") == rp_uuid and dep.get("version") == version
        ]
        if len(matches) != 1:
            return False
        banner = f"Rise of the Necromancer v{'.'.join(map(str, EXPECTED))} initialized."
        script = (root / "src" / "BP" / "scripts" / "main.js").read_text(encoding="utf-8")
        return banner in script
    except (OSError, KeyError, TypeError, ValueError, json.JSONDecodeError):
        return False


def prepare_source(root: pathlib.Path) -> bool:
    """Prepare older source trees; avoid rerunning version mutators on a finished tree."""
    if source_is_prepared(root):
        print("Source already prepared for v2.42.31; skipping chained preparers.")
        return False
    for prepare in PREPARERS:
        prepare(root)
    return True


def manifest_summary(bp_manifest, rp_manifest):
    """Report the manifest versions actually packaged, never a stale hard-coded value."""
    bp_version = ".".join(str(part) for part in bp_manifest["header"]["version"])
    rp_version = ".".join(str(part) for part in rp_manifest["header"]["version"])
    return f"MANIFESTS: BP {bp_version}; RP {rp_version}; UUID dependency matched"


def main():
    if not list((RP / "models" / "entity").glob("*.geo.json")):
        raise SystemExit("No creature geometry installed: clean model rebuild is in progress; packaging is blocked.")
    prepare_source(ROOT)
    from release_gate import audit_archive
    paint_thrall_texture_atlases(RP)
    optimize_resource_textures(RP)
    if not BP.is_dir() or not RP.is_dir():
        raise SystemExit("Expected source/src/BP and source/src/RP")
    bm, rm = check_pack(BP, "BP"), check_pack(RP, "RP")
    if bm["dependencies"][0]["uuid"] != rm["header"]["uuid"]:
        raise SystemExit("Behavior Pack does not depend on this Resource Pack UUID")
    if tuple(bm["dependencies"][0]["version"]) != EXPECTED:
        raise SystemExit("Behavior Pack Resource Pack dependency version mismatch")
    expected_script_modules = {"@minecraft/server": "2.11.0", "@minecraft/server-ui": "2.3.0"}
    actual_script_modules = {d.get("module_name"): d.get("version") for d in bm["dependencies"] if d.get("module_name")}
    if any(actual_script_modules.get(name) != version for name, version in expected_script_modules.items()):
        raise SystemExit(f"Bedrock Script API dependency mismatch: {actual_script_modules}")
    # Parse every JSON document in both packs.
    json_count = 0
    for pack in (BP, RP):
        for p in pack.rglob("*.json"):
            load(p); json_count += 1
    # Validate every client entity's texture and geometry references.
    client_count = 0
    for p in (RP / "entity").glob("*.entity.json"):
        d = load(p)["minecraft:client_entity"]["description"]
        for key, rel in d.get("textures", {}).items():
            if not (RP / (rel + ".png")).is_file():
                raise SystemExit(f"Missing texture {key}: {rel} ({p.name})")
        geometry_map = d.get("geometry", {})
        if not geometry_map:
            raise SystemExit(f"Missing rebuilt geometry mapping: {p.name}")
        if not d.get("render_controllers"):
            raise SystemExit(f"Missing rebuilt render-controller mapping: {p.name}")
        geo_ids = set()
        for gp in (RP / "models" / "entity").glob("*.json"):
            for g in load(gp).get("minecraft:geometry", []):
                geo_ids.add(g.get("description", {}).get("identifier"))
        for key, ref in d.get("geometry", {}).items():
            if ref not in geo_ids:
                raise SystemExit(f"Missing geometry {key}: {ref} ({p.name})")
        client_count += 1
    # Ensure the script entry and all referenced pack files exist.
    for module in bm["modules"]:
        if module["type"] == "script":
            entry = BP / module["entry"]
            if not entry.is_file():
                raise SystemExit(f"Missing script entry: {module['entry']}")
    files = []
    for folder, prefix in ((BP, "Gravebound_BP"), (RP, "Gravebound_RP")):
        for p in folder.rglob("*"):
            if p.is_file():
                files.append((p, f"{prefix}/{p.relative_to(folder).as_posix()}"))
    if not files:
        raise SystemExit("No pack files found")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUT, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p, name in sorted(files, key=lambda x:x[1]):
            z.write(p, name)
    with zipfile.ZipFile(OUT) as z:
        names = z.namelist()
        assert "Gravebound_BP/manifest.json" in names
        assert "Gravebound_RP/manifest.json" in names
        assert len(names) == len(set(names)), "Duplicate archive paths"
        bad = z.testzip()
        if bad: raise SystemExit(f"Corrupt ZIP member: {bad}")
    gate = audit_archive(OUT, EXPECTED)
    print("FINAL ARTIFACT RELEASE GATE: PASSED", gate)
    digest = hashlib.sha256(OUT.read_bytes()).hexdigest()
    print("PACKAGE VERSION: 2.42.31")
    print(f"PACKAGED: {OUT}")
    print(f"SIZE: {OUT.stat().st_size} bytes")
    print(f"SHA256: {digest}")
    print(f"FILES: {len(files)} | JSON: {json_count} | CLIENT ENTITIES: {client_count}")
    print(manifest_summary(bm, rm))
    print("ZIP: readable; both pack roots and unique paths verified")

if __name__ == "__main__":
    main()
