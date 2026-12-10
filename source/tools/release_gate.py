#!/usr/bin/env python3
"""Fail-closed Gravebound release gate: source and final .mcaddon audit.

The gate validates source semantics and the final packaged archive independently.

This is a static compatibility/integrity gate, not a substitute for launching
Minecraft Bedrock. Every check is deterministic and blocks release on failure.
"""
from __future__ import annotations
import argparse, io, json, re, struct, zipfile, uuid, math
from pathlib import Path, PurePosixPath

PACKS = {"BP": "Gravebound_BP", "RP": "Gravebound_RP"}
FORBIDDEN_MOLANG = ("query.attack_time", "query.is_attacking")
REQUIRED_CLIENT_ACTIONS = ("idle", "move", "attack", "hurt")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
TEXTURE_MEMORY_BUDGET = 140 * 1024 * 1024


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
    global_uuids = []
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
        for value in uuids:
            try:
                uuid.UUID(value)
            except Exception:
                fail(f"INVALID UUID IN {name}: {value!r}")
            global_uuids.append(value)
        manifests[pack] = m
    if len(global_uuids) != len(set(global_uuids)):
        fail("UUID COLLISION ACROSS BEHAVIOR/RESOURCE PACK MANIFESTS")
    bp, rp = manifests["Gravebound_BP"], manifests["Gravebound_RP"]
    rp_uuid = rp["header"]["uuid"]
    matching_rp = [d for d in bp.get("dependencies", []) if d.get("uuid") == rp_uuid and d.get("version") == rp["header"]["version"]]
    if len(matching_rp) != 1:
        fail("BP MUST DEPEND EXACTLY ONCE ON THE MATCHING RP UUID + VERSION")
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



# Query allowlist is intentionally narrow and context-aware. Any new query must
# be checked against the target Bedrock version and added with a regression test.
SUPPORTED_QUERY_CONTEXTS = {
    "anim_time": "animations",
    "hurt_time": "entity",
    "modified_move_speed": "entity",
    "variant": ("entity", "render_controllers"),
    "mark_variant": "render_controllers",
}
QUERY_TOKEN = re.compile(r"\b(?:query|q)\.([A-Za-z_][A-Za-z0-9_]*)")
ALIAS_TOKEN = re.compile(r"\b(Geometry|Texture|Material)\.([A-Za-z_][A-Za-z0-9_]*)")
ARRAY_TOKEN = re.compile(r"\bArray\.([A-Za-z_][A-Za-z0-9_]*)")


def strings_in(value, trail="$"):
    if isinstance(value, str):
        yield trail, value
    elif isinstance(value, dict):
        for key, child in value.items():
            yield from strings_in(child, f"{trail}.{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from strings_in(child, f"{trail}[{index}]")


def audit_molang_contexts(jsons, rp):
    for name, document in jsons.items():
        if not name.startswith(rp + "/"):
            continue
        if "/animations/" in name:
            context = "animations"
        elif "/entity/" in name and name.endswith(".entity.json"):
            context = "entity"
        elif "/render_controllers/" in name:
            context = "render_controllers"
        else:
            context = "other"
        for trail, value in strings_in(document):
            for match in QUERY_TOKEN.finditer(value):
                query = match.group(1)
                expected_context = SUPPORTED_QUERY_CONTEXTS.get(query)
                if expected_context is None:
                    fail(f"UNSUPPORTED MOLANG QUERY query.{query} ({name} {trail})")
                allowed_contexts = expected_context if isinstance(expected_context, (tuple, list, set)) else (expected_context,)
                if context not in allowed_contexts:
                    fail(f"MOLANG QUERY IN WRONG CONTEXT query.{query}: expected one of {allowed_contexts}, found {context} ({name} {trail})")


def audit_bone_graphs(geometries, geometry_parents):
    for gid, name in geometries.items():
        graph = geometry_parents[gid]
        visiting, visited = set(), set()
        def visit(node):
            if node in visiting:
                fail(f"BONE PARENT CYCLE {gid}/{node} ({name})")
            if node in visited:
                return
            visiting.add(node)
            parent = graph.get(node)
            if parent:
                visit(parent)
            visiting.remove(node)
            visited.add(node)
        for bone in graph:
            visit(bone)


def audit_render_controller_links(clients, render_controllers):
    for name, wrapper in clients.items():
        desc = wrapper.get("minecraft:client_entity", {}).get("description", {})
        geometry_aliases = desc.get("geometry", {})
        texture_aliases = desc.get("textures", {})
        material_aliases = desc.get("materials", {})
        for rid in desc.get("render_controllers", []):
            controller = render_controllers.get(rid)
            if controller is None:
                fail(f"MISSING RENDER CONTROLLER {rid} ({name})")
            arrays = controller.get("arrays", {})
            array_defs = {}
            for kind in ("geometries", "textures", "materials"):
                group = arrays.get(kind, {})
                if not isinstance(group, dict):
                    fail(f"INVALID RENDER CONTROLLER ARRAY GROUP {rid}/{kind} ({name})")
                for array_id, values in group.items():
                    if not isinstance(values, list) or not values:
                        fail(f"EMPTY/INVALID RENDER CONTROLLER ARRAY {rid}/{array_id} ({name})")
                    if not array_id.startswith("Array."):
                        fail(f"INVALID RENDER ARRAY IDENTIFIER {rid}/{array_id} ({name})")
                    array_defs[array_id.split(".", 1)[1]] = (kind, values)
                    aliases = {"geometries": geometry_aliases, "textures": texture_aliases, "materials": material_aliases}[kind]
                    prefix = {"geometries": "Geometry", "textures": "Texture", "materials": "Material"}[kind]
                    for value in values:
                        if not isinstance(value, str) or not value.startswith(prefix + "."):
                            fail(f"INVALID {kind.upper()} ARRAY ITEM {rid}/{array_id}: {value!r} ({name})")
                        alias = value[len(prefix) + 1:]
                        if alias not in aliases:
                            fail(f"UNRESOLVED {prefix.upper()} ALIAS {alias} IN {rid}/{array_id} ({name})")
            for trail, value in strings_in(controller):
                for array_id in ARRAY_TOKEN.findall(value):
                    if array_id not in array_defs:
                        fail(f"UNRESOLVED RENDER ARRAY {array_id} ({rid} {name} {trail})")
                for prefix, alias in ALIAS_TOKEN.findall(value):
                    aliases = {"Geometry": geometry_aliases, "Texture": texture_aliases, "Material": material_aliases}[prefix]
                    if alias not in aliases:
                        fail(f"UNRESOLVED {prefix.upper()} ALIAS {alias} ({rid} {name} {trail})")
            for trail, value in strings_in(controller):
                for array_id, maximum in re.findall(r"Array\.([A-Za-z_][A-Za-z0-9_]*)\s*\[\s*math\.clamp\([^,]+,\s*[-\d.]+,\s*([-\d.]+)\s*\)\s*\]", value):
                    if array_id not in array_defs:
                        fail(f"UNRESOLVED RENDER ARRAY {array_id} ({rid} {name})")
                    max_index = float(maximum)
                    if max_index < 0 or max_index >= len(array_defs[array_id][1]):
                        fail(f"RENDER ARRAY INDEX OUT OF RANGE {array_id}[{max_index}] size={len(array_defs[array_id][1])} ({rid} {name})")


def audit_localization(files, rp):
    languages_path = f"{rp}/texts/languages.json"
    if languages_path not in files:
        fail(f"MISSING LANGUAGES INDEX: {languages_path}")
    languages = parse_json(files[languages_path], languages_path)
    if not isinstance(languages, list) or not languages:
        fail(f"INVALID LANGUAGES INDEX: {languages_path}")
    for locale in languages:
        if not isinstance(locale, str) or not re.fullmatch(r"[A-Za-z0-9_]+", locale):
            fail(f"INVALID LOCALE IDENTIFIER: {locale!r}")
        path = f"{rp}/texts/{locale}.lang"
        if path not in files:
            fail(f"MISSING REGISTERED LANGUAGE FILE: {path}")
        try:
            content = files[path].decode("utf-8")
        except UnicodeDecodeError as exc:
            fail(f"LANGUAGE FILE IS NOT UTF-8 {path}: {exc}")
        for number, line in enumerate(content.splitlines(), 1):
            if not line.strip():
                continue
            if line.lstrip().startswith("#") or "=" not in line:
                fail(f"MALFORMED LANG ENTRY {path}:{number}: expected key=value")
            key, value = line.split("=", 1)
            if not key or key.strip() != key or "\r" in value or "\n" in value:
                fail(f"MALFORMED LANG ENTRY {path}:{number}")




def audit_texture_atlases(files, rp):
    for atlas_name in ("item_texture.json", "terrain_texture.json"):
        path = f"{rp}/textures/{atlas_name}"
        if path not in files:
            fail(f"MISSING TEXTURE ATLAS: {path}")
        doc = parse_json(files[path], path)
        expected = "atlas.items" if atlas_name == "item_texture.json" else "atlas.terrain"
        if doc.get("texture_name") != expected:
            fail(f"INVALID TEXTURE ATLAS NAME {path}: expected {expected}")
        texture_data = doc.get("texture_data")
        if not isinstance(texture_data, dict) or not texture_data:
            fail(f"INVALID TEXTURE ATLAS DATA: {path}")
        for alias, entry in texture_data.items():
            paths = entry.get("textures") if isinstance(entry, dict) else None
            if not isinstance(paths, list) or not paths:
                fail(f"TEXTURE ATLAS PATHS MUST BE A NONEMPTY ARRAY: {path}/{alias}")
            for texture_path in paths:
                if not isinstance(texture_path, str) or not texture_path.startswith("textures/") or ".." in PurePosixPath(texture_path).parts:
                    fail(f"INVALID TEXTURE ATLAS PATH: {path}/{alias} -> {texture_path!r}")
                image_path = f"{rp}/{texture_path}.png"
                if image_path not in files:
                    fail(f"MISSING TEXTURE ATLAS IMAGE: {image_path}")

def audit_sound_definitions(files, rp, bp):
    path = f"{rp}/sounds/sound_definitions.json"
    if path not in files:
        fail(f"MISSING SOUND DEFINITIONS: {path}")
    doc = parse_json(files[path], path)
    if doc.get("format_version") not in ("1.14.0", "1.20.20"):
        fail(f"UNSUPPORTED SOUND DEFINITIONS FORMAT VERSION: {doc.get('format_version')!r}")
    definitions = doc.get("sound_definitions")
    if not isinstance(definitions, dict) or not definitions:
        fail(f"INVALID SOUND DEFINITIONS MAP: {path}")
    valid_categories = {"ui", "music", "record", "weather", "hostile", "neutral", "player", "block", "ambient", "voice", "sound"}
    referenced = set()
    script = files.get(f"{bp}/scripts/main.js", b"").decode("utf-8", errors="replace")
    for event_id, definition in definitions.items():
        if not isinstance(definition, dict) or definition.get("category") not in valid_categories:
            fail(f"INVALID SOUND CATEGORY/DEFINITION: {event_id}")
        sounds = definition.get("sounds")
        if not isinstance(sounds, list) or not sounds:
            fail(f"SOUND EVENT HAS NO SOUND FILES: {event_id}")
        suffix = event_id.removeprefix("gravebound.")
        if event_id.startswith("gravebound.") and f'"{suffix}"' not in script:
            fail(f"UNUSED SOUND EVENT IN SCRIPT CONTRACT: {event_id}")
        for entry in sounds:
            sound_name = entry if isinstance(entry, str) else entry.get("name") if isinstance(entry, dict) else None
            if not isinstance(sound_name, str) or not sound_name.startswith("sounds/") or ".." in PurePosixPath(sound_name).parts:
                fail(f"INVALID SOUND FILE PATH: {event_id} -> {entry!r}")
            if isinstance(entry, dict):
                for field in ("pitch", "volume"):
                    value = entry.get(field, 1.0)
                    if not isinstance(value, (int, float)) or value <= 0:
                        fail(f"INVALID SOUND {field.upper()}: {event_id} -> {entry!r}")
            matches = [f"{rp}/{sound_name}{ext}" for ext in (".ogg", ".wav", ".fsb") if f"{rp}/{sound_name}{ext}" in files]
            if len(matches) != 1:
                fail(f"MISSING OR AMBIGUOUS SOUND ASSET: {event_id} -> {sound_name}")
            audio_path = matches[0]
            if audio_path.endswith(".ogg") and not files[audio_path].startswith(b"OggS"):
                fail(f"INVALID OGG FILE HEADER: {audio_path}")
            referenced.add(audio_path)
    all_audio = {n for n in files if n.startswith(rp + "/sounds/") and n.lower().endswith((".ogg", ".wav", ".fsb"))}
    unreferenced = sorted(all_audio - referenced)
    if unreferenced:
        fail(f"UNREFERENCED AUDIO ASSETS: {unreferenced}")

def audit_entity_pairs(jsons, bp, clients):
    bp_ids = {}
    for name, wrapper in jsons.items():
        if not name.startswith(bp + "/entities/") or not name.endswith(".json"):
            continue
        identifier = wrapper.get("minecraft:entity", {}).get("description", {}).get("identifier")
        if identifier:
            if identifier in bp_ids:
                fail(f"DUPLICATE BP ENTITY IDENTIFIER {identifier}")
            bp_ids[identifier] = name
    rp_ids = {}
    for name, wrapper in clients.items():
        identifier = wrapper.get("minecraft:client_entity", {}).get("description", {}).get("identifier")
        if identifier in rp_ids:
            fail(f"DUPLICATE RP CLIENT ENTITY IDENTIFIER {identifier}")
        rp_ids[identifier] = name
    missing = sorted(set(bp_ids) - set(rp_ids))
    extra = sorted(set(rp_ids) - set(bp_ids))
    if missing or extra:
        fail(f"BP/RP ENTITY IDENTIFIER MISMATCH missing_client={missing} missing_behavior={extra}")
    return bp_ids


def audit_all_animation_rigs(clients, animations, geometry_bones):
    checked = 0
    for name, wrapper in clients.items():
        desc = wrapper.get("minecraft:client_entity", {}).get("description", {})
        geometry_ids = list(desc.get("geometry", {}).values())
        for alias, animation_id in desc.get("animations", {}).items():
            if not isinstance(animation_id, str) or animation_id not in animations:
                continue
            animated_bones = set(animations[animation_id].get("bones", {}))
            if not animated_bones:
                fail(f"ANIMATION HAS NO BONES {animation_id} ({name}, alias={alias})")
            for geometry_id in geometry_ids:
                rig = geometry_bones.get(geometry_id, set())
                missing_bones = sorted(animated_bones - rig)
                if missing_bones:
                    fail(f"ANIMATION BONE MISSING {animation_id} / {geometry_id}: {missing_bones} ({name}, alias={alias})")
                checked += 1
    return checked

def audit_source_files(files, expected_version=None):
    jsons = json_files(files)
    bp, rp = "Gravebound_BP", "Gravebound_RP"
    manifests = manifest_check(jsons, expected_version)
    if expected_version:
        banner_version = ".".join(str(part) for part in expected_version)
        main_path = f"{bp}/scripts/main.js"
        if main_path not in files:
            fail(f"MISSING STARTUP SCRIPT: {main_path}")
        main_source = files[main_path].decode("utf-8", errors="replace")
        banners = re.findall(r"Rise of the Necromancer v([0-9]+\.[0-9]+\.[0-9]+) initialized\.", main_source)
        if banners != [banner_version]:
            fail(f"STARTUP VERSION BANNER MISMATCH: expected {banner_version}, found {banners}")

    # All image assets must be real, decodable PNGs.
    pngs = {name for name in files if name.lower().endswith(".png")}
    for name in pngs:
        png_check(files[name], name)

    # Enforce a conservative Tier 1 texture-memory budget. Estimate is
    # width * height * 4 bytes per texture, matching Creator Tools guidance.
    texture_memory_bytes = 0
    texture_prefix = f"{rp}/textures/"
    for name in pngs:
        if name.startswith(texture_prefix):
            width, height = struct.unpack(">II", files[name][16:24])
            texture_memory_bytes += width * height * 4
    if texture_memory_bytes > TEXTURE_MEMORY_BUDGET:
        fail(
            "TEXTURE MEMORY BUDGET EXCEEDED: "
            f"{texture_memory_bytes} > {TEXTURE_MEMORY_BUDGET} bytes"
        )

    # Geometry identifiers and rigs must be unique and structurally sound.
    geometries = {}
    geometry_bones = {}
    geometry_parents = {}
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
                if bone.get("locators") and ("rotation" not in bone or not isinstance(bone.get("rotation"), list) or len(bone["rotation"]) != 3):
                    fail(f"LOCATOR BONE MISSING ROTATION {gid}/{bone.get('name')} ({name})")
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
            geometry_parents[gid] = {b["name"]: b.get("parent") for b in bones}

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
    audit_bone_graphs(geometries, geometry_parents)
    audit_molang_contexts(jsons, rp)
    audit_entity_pairs(jsons, bp, clients)
    audit_render_controller_links(clients, render_controllers)
    audit_localization(files, rp)
    audit_sound_definitions(files, rp, bp)
    audit_texture_atlases(files, rp)
    all_rig_animation_checks = 0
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
                if not active:
                    fail(f"ANIMATION HAS NO BONES {aid} ({name}, action={action})")
                all_entity_bones = set().union(*(geometry_bones[g] for g in desc.get("geometry", {}).values()))
                if not (active & all_entity_bones):
                    fail(f"{action.upper()} ANIMATION DOES NOT TOUCH ANY ENTITY RIG BONE ({name})")

    all_rig_animation_checks = audit_all_animation_rigs(clients, animations, geometry_bones)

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
        "all_form_animation_checks": all_rig_animation_checks,
        "texture_memory_bytes": texture_memory_bytes,
    }


def audit_archive(path: Path, expected_version=None):
    try:
        with zipfile.ZipFile(path) as z:
            infos = z.infolist()
            names = [i.filename for i in infos]
            if len(names) != len(set(names)):
                fail("FINAL MCADDON CONTAINS DUPLICATE ZIP PATHS")
            if len(infos) > 5000 or sum(i.file_size for i in infos) > 268435456:
                fail("FINAL MCADDON EXCEEDS SAFE ARCHIVE LIMITS")
            lowered = {}
            for info in infos:
                member = PurePosixPath(info.filename)
                if member.is_absolute() or ".." in member.parts or "\\" in info.filename:
                    fail(f"UNSAFE ZIP MEMBER PATH: {info.filename}")
                key = info.filename.casefold()
                if key in lowered and lowered[key] != info.filename:
                    fail(f"CASE-COLLIDING ZIP PATHS: {lowered[key]} / {info.filename}")
                lowered[key] = info.filename
                if info.flag_bits & 0x1:
                    fail(f"ENCRYPTED ZIP MEMBER NOT ALLOWED: {info.filename}")
                mode = (info.external_attr >> 16) & 0o170000
                if mode == 0o120000:
                    fail(f"SYMLINK ZIP MEMBER NOT ALLOWED: {info.filename}")
                if info.file_size > 67108864:
                    fail(f"ZIP MEMBER TOO LARGE: {info.filename}")
                if info.file_size > 1048576 and info.compress_size and info.file_size / info.compress_size > 200:
                    fail(f"SUSPICIOUS ZIP COMPRESSION RATIO: {info.filename}")
            bad = z.testzip()
            if bad:
                fail(f"CORRUPT ZIP MEMBER: {bad}")
            if "Gravebound_BP/manifest.json" not in names or "Gravebound_RP/manifest.json" not in names:
                fail("FINAL MCADDON DOES NOT CONTAIN BOTH PACK ROOTS")
            if any(i.file_size == 0 for i in infos if not i.is_dir()):
                fail("FINAL MCADDON CONTAINS EMPTY FILES")
            files = {i.filename: z.read(i) for i in infos if not i.is_dir()}
    except zipfile.BadZipFile as exc:
        fail(f"FINAL MCADDON IS NOT A VALID ZIP: {exc}")
    return audit_source_files(files, expected_version)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path)
    parser.add_argument("--archive", type=Path)
    parser.add_argument("--version", default="2.42.31")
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
