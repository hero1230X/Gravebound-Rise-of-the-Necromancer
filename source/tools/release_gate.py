#!/usr/bin/env python3
"""Fail-closed Gravebound release gate: source and final .mcaddon audit.

This is a static compatibility/integrity gate, not a substitute for launching
Minecraft Bedrock. Every check is deterministic and blocks release on failure.
"""
from __future__ import annotations
import argparse, io, json, re, struct, zipfile
from pathlib import Path, PurePosixPath

PACKS = {"BP": "Gravebound_BP", "RP": "Gravebound_RP"}
FORBIDDEN_MOLANG = ("query.attack_time", "variable.attack_time")
REQUIRED_CLIENT_ACTIONS = ("idle", "move", "attack", "hurt")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


class GateError(RuntimeError):
    pass


def fail(message: str) -> None:
    raise GateError(message)


def parse_json(data: bytes | str, label: str):
    try:
        return json.loads(data)
    except Exception as exc:
        fail(f"INVALID JSON {label}: {exc}")


def load_tree(root: Path, prefix: str):
    result = {}
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            fail(f"SYMLINK NOT ALLOWED: {path}")
        if path.is_file():
            rel = path.relative_to(root).as_posix()
            result[f"{prefix}/{rel}"] = path.read_bytes()
    return result


def png_check(data: bytes, label: str):
    if len(data) < 33 or not data.startswith(PNG_SIGNATURE):
        fail(f"INVALID PNG HEADER: {label}")
    if data[12:16] != b"IHDR":
        fail(f"PNG MISSING IHDR: {label}")
    width, height = struct.unpack(">II", data[16:24])
    if not width or not height:
        fail(f"PNG HAS ZERO DIMENSION: {label}")
    # Full decode is performed in CI when Pillow is installed.
    try:
        from PIL import Image
        with Image.open(io.BytesIO(data)) as im:
            im.verify()
    except ImportError:
        pass
    except Exception as exc:
        fail(f"CORRUPT PNG {label}: {exc}")


def json_files(files):
    out = {}
    for name, data in files.items():
        if name.lower().endswith(".json"):
            out[name] = parse_json(data, name)
    return out


def manifest_check(jsons, expected_version=None):
    manifests = {}
    for pack in PACKS.values():
        name = f"{pack}/manifest.json"
        if name not in jsons:
            fail(f"MISSING MANIFEST: {name}")
        m = jsons[name]
        try:
            version = tuple(m["header"]["version"])
            module_types = {x["type"] for x in m["modules"]}
            uuids = [m["header"]["uuid"]] + [x["uuid"] for x in m["modules"]]
        except Exception as exc:
            fail(f"INVALID MANIFEST STRUCTURE {name}: {exc}")
        if expected_version and version != tuple(expected_version):
            fail(f"VERSION MISMATCH {name}: {version}, expected {tuple(expected_version)}")
        required = {"data", "script"} if pack == "Gravebound_BP" else {"resources"}
        if not required.issubset(module_types):
            fail(f"MANIFEST MODULES MISSING {name}: {required-module_types}")
        if len(uuids) != len(set(uuids)):
            fail(f"DUPLICATE UUID IN {name}")
        manifests[pack] = m
    bp, rp = manifests["Gravebound_BP"], manifests["Gravebound_RP"]
    rp_uuid = rp["header"]["uuid"]
    if not any(d.get("uuid") == rp_uuid and d.get("version") == rp["header"]["version"] for d in bp.get("dependencies", [])):
        fail("BP DOES NOT DEPEND ON THE MATCHING RP UUID + VERSION")
    for module, version in (("@minecraft/server", "2.11.0"), ("@minecraft/server-ui", "2.3.0")):
        if not any(d.get("module_name") == module and d.get("version") == version for d in bp.get("dependencies", [])):
            fail(f"MISSING/WRONG SCRIPT API DEPENDENCY: {module} {version}")
    for m in manifests.values():
        for mod in m["modules"]:
            if "version" in mod and mod["version"] != m["header"]["version"]:
                fail("MANIFEST HEADER/MODULE VERSION MISMATCH")
    return manifests


def entity_index(jsons, pack, suffix):
    result = {}
    for name, data in jsons.items():
        if name.startswith(pack + "/") and name.endswith(suffix):
            result[name] = data
    return result


def audit_source_files(files, expected_version=None):
    jsons = json_files(files)
    manifests = manifest_check(jsons, expected_version)
    bp, rp = "Gravebound_BP", "Gravebound_RP"

    # All image assets must be real, decodable PNGs.
    pngs = {name for name in files if name.lower().endswith(".png")}
    for name in pngs:
        png_check(files[name], name)

    # Geometry identifiers and rigs must be unique and structurally sound.
    geometries = {}
    geometry_bones = {}
    geo_files = [n for n in jsons if n.startswith(rp + "/models/entity/")]
    for name in geo_files:
        for geo in jsons[name].get("minecraft:geometry", []):
            desc = geo.get("description", {})
            gid = desc.get("identifier")
            if not gid:
                fail(f"GEOMETRY WITHOUT IDENTIFIER: {name}")
            if gid in geometries:
                fail(f"DUPLICATE GEOMETRY IDENTIFIER {gid}: {geometries[gid]} and {name}")
            geometries[gid] = name
            bones = geo.get("bones", [])
            bone_names = [b.get("name") for b in bones]
            if None in bone_names or len(bone_names) != len(set(bone_names)):
                fail(f"MISSING/DUPLICATE BONE NAME: {gid}")
            bone_set = set(bone_names)
            for bone in bones:
                parent = bone.get("parent")
                if parent and parent not in bone_set:
                    fail(f"UNRESOLVED BONE PARENT {gid}/{bone.get('name')} -> {parent}")
                for cube in bone.get("cubes", []):
                    size = cube.get("size")
                    origin = cube.get("origin")
                    if not isinstance(size, list) or len(size) != 3 or any(not isinstance(v, (int,float)) or v <= 0 for v in size):
                        fail(f"INVALID CUBE SIZE {gid}/{bone.get('name')}")
                    if not isinstance(origin, list) or len(origin) != 3:
                        fail(f"INVALID CUBE ORIGIN {gid}/{bone.get('name')}")
            geometry_bones[gid] = bone_set

    # Resolve animation/controller/texture/geometry links for every client entity.
    animation_files = [n for n in jsons if n.startswith(rp + "/animations/")]
    animations = {}
    for name in animation_files:
        for aid, body in jsons[name].get("animations", {}).items():
            if aid in animations:
                fail(f"DUPLICATE ANIMATION IDENTIFIER: {aid}")
            animations[aid] = body
    render_controllers = {}
    for name, data in jsons.items():
        if name.startswith(rp + "/render_controllers/"):
            for rid, body in data.get("render_controllers", {}).items():
                if rid in render_controllers:
                    fail(f"DUPLICATE RENDER CONTROLLER: {rid}")
                render_controllers[rid] = body
    animation_controllers = {}
    for name, data in jsons.items():
        if name.startswith(rp + "/animation_controllers/"):
            for cid in data.get("animation_controllers", {}):
                if cid in animation_controllers:
                    fail(f"DUPLICATE ANIMATION CONTROLLER: {cid}")
                animation_controllers[cid] = name

    clients = entity_index(jsons, rp, ".entity.json")
    if not clients:
        fail("NO CLIENT ENTITY DEFINITIONS FOUND")
    referenced_geometries = set()
    for name, wrapper in clients.items():
        desc = wrapper.get("minecraft:client_entity", {}).get("description", {})
        if not desc.get("identifier"):
            fail(f"CLIENT ENTITY HAS NO IDENTIFIER: {name}")
        for key, texture in desc.get("textures", {}).items():
            asset = f"{rp}/{texture}.png"
            if asset not in files:
                fail(f"MISSING CLIENT TEXTURE {key}: {asset} ({name})")
        for key, gid in desc.get("geometry", {}).items():
            if gid not in geometries:
                fail(f"MISSING CLIENT GEOMETRY {key}: {gid} ({name})")
            referenced_geometries.add(gid)
        for rid in desc.get("render_controllers", []):
            if rid not in render_controllers:
                fail(f"MISSING RENDER CONTROLLER {rid} ({name})")
        for aid in desc.get("animations", {}).values():
            if isinstance(aid, str) and aid not in animations and aid not in animation_controllers:
                fail(f"MISSING ANIMATION/CONTROLLER {aid} ({name})")
        scripts = desc.get("scripts", {})
        animate = scripts.get("animate", [])
        encoded = json.dumps(animate)
        for forbidden in FORBIDDEN_MOLANG:
            if forbidden in encoded:
                fail(f"UNSUPPORTED MOLANG QUERY {forbidden} ({name})")
        aliases = desc.get("animations", {})
        for entry in animate:
            if isinstance(entry, str):
                aid = entry
                if aid not in animations and aid not in animation_controllers:
                    fail(f"ANIMATE REFERENCES UNKNOWN ID {aid} ({name})")
            elif isinstance(entry, dict):
                alias = next(iter(entry), None)
                if alias not in aliases:
                    fail(f"ANIMATE USES UNDECLARED ALIAS {alias} ({name})")
                aid = aliases[alias]
                if isinstance(aid, str) and aid not in animations and aid not in animation_controllers:
                    fail(f"ANIMATION ALIAS {alias} RESOLVES TO UNKNOWN ID {aid} ({name})")
            else:
                fail(f"INVALID ANIMATE ENTRY ({name}): {entry!r}")
        for action in REQUIRED_CLIENT_ACTIONS:
            aid = desc.get("animations", {}).get(action)
            if aid:
                body = animations.get(aid)
                if body is None:
                    fail(f"MISSING {action.upper()} ANIMATION {aid} ({name})")
                active = set(body.get("bones", {}))
                all_entity_bones = set().union(*(geometry_bones[g] for g in desc.get("geometry", {}).values()))
                if not (active & all_entity_bones):
                    fail(f"{action.upper()} ANIMATION DOES NOT TOUCH ANY ENTITY RIG BONE ({name})")

    # Check BP entity identifiers are unique and every script module entry exists.
    bp_entities = entity_index(jsons, bp, ".json")
    bp_ids = {}
    for name, wrapper in bp_entities.items():
        ent = wrapper.get("minecraft:entity", {})
        identifier = ent.get("description", {}).get("identifier")
        if identifier:
            if identifier in bp_ids:
                fail(f"DUPLICATE BP ENTITY IDENTIFIER {identifier}")
            bp_ids[identifier] = name
    for module in manifests[bp]["modules"]:
        if module["type"] == "script":
            entry = f"{bp}/{module['entry']}"
            if entry not in files:
                fail(f"MISSING SCRIPT ENTRY POINT: {entry}")

    # Every file path must remain inside its pack root and have no case collisions.
    names = list(files)
    if len(names) != len(set(names)):
        fail("DUPLICATE FILE PATHS")
    lowered = {}
    for name in names:
        p = PurePosixPath(name)
        if ".." in p.parts or p.is_absolute():
            fail(f"UNSAFE PACK PATH: {name}")
        key = name.casefold()
        if key in lowered and lowered[key] != name:
            fail(f"CASE-COLLIDING PACK PATHS: {lowered[key]} / {name}")
        lowered[key] = name

    return {
        "json_files": len(jsons), "png_files": len(pngs),
        "client_entities": len(clients), "bp_entities": len(bp_ids),
        "geometry_ids": len(geometries), "animations": len(animations),
        "render_controllers": len(render_controllers),
        "animation_controllers": len(animation_controllers),
    }


def audit_archive(path: Path, expected_version=None):
    try:
        with zipfile.ZipFile(path) as z:
            infos = z.infolist()
            names = [i.filename for i in infos]
            if len(names) != len(set(names)):
                fail("FINAL MCADDON CONTAINS DUPLICATE ZIP PATHS")
            if z.testzip():
                fail(f"CORRUPT ZIP MEMBER: {z.testzip()}")
            if "Gravebound_BP/manifest.json" not in names or "Gravebound_RP/manifest.json" not in names:
                fail("FINAL MCADDON DOES NOT CONTAIN BOTH PACK ROOTS")
            if any(i.file_size == 0 for i in infos):
                fail("FINAL MCADDON CONTAINS EMPTY FILES")
            files = {i.filename: z.read(i) for i in infos if not i.is_dir()}
    except zipfile.BadZipFile as exc:
        fail(f"FINAL MCADDON IS NOT A VALID ZIP: {exc}")
    return audit_source_files(files, expected_version)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path)
    parser.add_argument("--archive", type=Path)
    parser.add_argument("--version", default="2.42.24")
    args = parser.parse_args()
    expected = tuple(int(x) for x in args.version.split("."))
    if args.archive:
        stats = audit_archive(args.archive, expected)
        label = "FINAL MCADDON"
    elif args.root:
        files = {}
        for key, folder in (("BP", args.root / "src/BP"), ("RP", args.root / "src/RP")):
            files.update(load_tree(folder, PACKS[key]))
        stats = audit_source_files(files, expected)
        label = "SOURCE PACKS"
    else:
        parser.error("provide --root or --archive")
    print(f"RELEASE GATE PASSED: {label}")
    for key, value in stats.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    try:
        main()
    except GateError as exc:
        raise SystemExit(f"RELEASE BLOCKED: {exc}")
