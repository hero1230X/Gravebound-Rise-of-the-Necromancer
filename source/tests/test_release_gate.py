"""Regression tests proving the release gate blocks known-bad pack states."""
from pathlib import Path
import json
import pytest
from tools.release_gate import GateError, PACKS, audit_source_files, load_tree

ROOT = Path(__file__).resolve().parents[1]


def source_files():
    files = {}
    for key, folder in (("BP", ROOT / "src/BP"), ("RP", ROOT / "src/RP")):
        files.update(load_tree(folder, PACKS[key]))
    return files


def test_partial_creature_rebuild_keeps_full_release_gate_closed():
    stats = audit_source_files(source_files(), (2, 42, 31))
    assert stats["client_entities"] >= 20
    assert stats["geometry_ids"] == 5
    assert stats["geometry_ids"] < stats["client_entities"]


def test_release_gate_rejects_unsupported_is_attacking_query():
    files = source_files()
    path = "Gravebound_RP/entity/crypt_stalker.entity.json"
    data = json.loads(files[path])
    animate = data["minecraft:client_entity"]["description"]["scripts"]["animate"]
    animate.append({"animation.gravebound.crypt_stalker.attack": "query.is_attacking"})
    files[path] = json.dumps(data).encode()
    with pytest.raises(GateError, match="UNSUPPORTED MOLANG QUERY"):
        audit_source_files(files, (2, 42, 31))


def test_release_gate_rejects_missing_geometry():
    files = source_files()
    path = "Gravebound_RP/entity/crypt_stalker.entity.json"
    data = json.loads(files[path])
    data["minecraft:client_entity"]["description"]["geometry"]["default"] = "geometry.gravebound:missing"
    files[path] = json.dumps(data).encode()
    with pytest.raises(GateError, match="MISSING CLIENT GEOMETRY"):
        audit_source_files(files, (2, 42, 31))


def test_release_gate_rejects_missing_texture():
    files = source_files()
    path = "Gravebound_RP/entity/crypt_stalker.entity.json"
    data = json.loads(files[path])
    data["minecraft:client_entity"]["description"]["textures"]["default"] = "textures/entity/not_a_real_texture"
    files[path] = json.dumps(data).encode()
    with pytest.raises(GateError, match="MISSING CLIENT TEXTURE"):
        audit_source_files(files, (2, 42, 31))


def test_release_gate_rejects_duplicate_geometry_identifiers():
    files = source_files()
    path = next(n for n in files if n.startswith("Gravebound_RP/models/entity/") and n.endswith(".json"))
    data = json.loads(files[path])
    first = data["minecraft:geometry"][0]
    data["minecraft:geometry"].append(first)
    files[path] = json.dumps(data).encode()
    with pytest.raises(GateError, match="DUPLICATE GEOMETRY IDENTIFIER"):
        audit_source_files(files, (2, 42, 31))

def test_release_gate_accepts_supported_attack_time_variable():
    files = source_files()
    path = "Gravebound_RP/entity/crypt_stalker.entity.json"
    data = json.loads(files[path])
    animate = data["minecraft:client_entity"]["description"]["scripts"]["animate"]
    animate.append({"attack": "variable.attack_time > 0.0"})
    files[path] = json.dumps(data).encode()
    audit_source_files(files, (2, 42, 31))


def test_release_gate_rejects_unknown_molang_query_anywhere_in_resource_pack():
    files = source_files()
    path = "Gravebound_RP/render_controllers/gravebound.render_controllers.json"
    data = json.loads(files[path])
    data["render_controllers"]["controller.render.gravebound"]["geometry"] += " + query.not_a_real_bedrock_query"
    files[path] = json.dumps(data).encode()
    with pytest.raises(GateError, match="UNSUPPORTED MOLANG QUERY"):
        audit_source_files(files, (2, 42, 31))


def test_release_gate_rejects_unsupported_is_variant_query():
    files = source_files()
    path = "Gravebound_RP/entity/crypt_stalker.entity.json"
    data = json.loads(files[path])
    data["minecraft:client_entity"]["description"]["scripts"]["animate"].append({"idle": "query.is_variant(2)"})
    files[path] = json.dumps(data).encode()
    with pytest.raises(GateError, match="UNSUPPORTED MOLANG QUERY query.is_variant"):
        audit_source_files(files, (2, 42, 31))


def test_release_gate_accepts_entity_variant_query():
    files = source_files()
    path = "Gravebound_RP/entity/crypt_stalker.entity.json"
    data = json.loads(files[path])
    data["minecraft:client_entity"]["description"]["scripts"]["animate"].append({"idle": "query.variant == 2"})
    files[path] = json.dumps(data).encode()
    audit_source_files(files, (2, 42, 31))


def test_release_gate_rejects_locator_bone_without_rotation():
    files = source_files()
    path = next(n for n in files if n.startswith("Gravebound_RP/models/entity/") and n.endswith(".json"))
    data = json.loads(files[path])
    target = next((b for g in data["minecraft:geometry"] for b in g.get("bones", []) if b.get("locators")), None)
    if target is None:
        pytest.skip("Selected geometry has no locators")
    target.pop("rotation", None)
    files[path] = json.dumps(data).encode()
    with pytest.raises(GateError, match="LOCATOR BONE MISSING ROTATION"):
        audit_source_files(files, (2, 42, 31))


def test_release_gate_rejects_empty_animation_bone_map():
    files = source_files()
    path = "Gravebound_RP/animations/gravebound.animation.json"
    data = json.loads(files[path])
    animation = next(v for v in data["animations"].values() if v.get("bones"))
    animation["bones"] = {}
    files[path] = json.dumps(data).encode()
    with pytest.raises(GateError, match="ANIMATION HAS NO BONES"):
        audit_source_files(files, (2, 42, 31))


def test_release_gate_rejects_query_in_wrong_molang_context():
    files = source_files()
    path = "Gravebound_RP/animations/gravebound.animation.json"
    data = json.loads(files[path])
    data["animations"][next(iter(data["animations"]))]["anim_time_update"] = "query.variant"
    files[path] = json.dumps(data).encode()
    with pytest.raises(GateError, match="MOLANG QUERY IN WRONG CONTEXT"):
        audit_source_files(files, (2, 42, 31))


def test_release_gate_rejects_behavior_entity_without_matching_client_entity():
    files = source_files()
    path = "Gravebound_BP/entities/crypt_stalker.json"
    data = json.loads(files[path])
    data["minecraft:entity"]["description"]["identifier"] = "gravebound:missing_client"
    files[path] = json.dumps(data).encode()
    with pytest.raises(GateError, match="BP/RP ENTITY IDENTIFIER MISMATCH"):
        audit_source_files(files, (2, 42, 31))


def test_release_gate_rejects_render_controller_alias_that_does_not_exist():
    files = source_files()
    path = "Gravebound_RP/entity/skeletal_thrall.entity.json"
    data = json.loads(files[path])
    del data["minecraft:client_entity"]["description"]["geometry"]["bone_guard_common"]
    files[path] = json.dumps(data).encode()
    with pytest.raises(GateError, match="UNRESOLVED GEOMETRY ALIAS"):
        audit_source_files(files, (2, 42, 31))


def test_release_gate_rejects_render_controller_array_index_out_of_range():
    files = source_files()
    path = "Gravebound_RP/render_controllers/gravebound.render_controllers.json"
    data = json.loads(files[path])
    data["render_controllers"]["controller.render.gravebound"]["geometry"] = "Array.gravebound_models[math.clamp(query.variant, 0.0, 42.0)]"
    files[path] = json.dumps(data).encode()
    with pytest.raises(GateError, match="RENDER ARRAY INDEX OUT OF RANGE"):
        audit_source_files(files, (2, 42, 31))


def test_release_gate_checks_every_animation_against_every_geometry_form():
    files = source_files()
    geometry_path = "Gravebound_RP/models/entity/bone_guard_common.geo.json"
    geometry = json.loads(files[geometry_path])
    bones = geometry["minecraft:geometry"][0]["bones"]
    geometry["minecraft:geometry"][0]["bones"] = [b for b in bones if b["name"] != "right_arm"]
    for bone in geometry["minecraft:geometry"][0]["bones"]:
        if bone["name"] == "sword":
            bone["parent"] = "body"
    files[geometry_path] = json.dumps(geometry).encode()
    with pytest.raises(GateError, match="ANIMATION BONE MISSING"):
        audit_source_files(files, (2, 42, 31))


def test_release_gate_rejects_bone_parent_cycles():
    files = source_files()
    path = next(n for n in files if n.startswith("Gravebound_RP/models/entity/") and n.endswith(".json"))
    data = json.loads(files[path])
    bone = data["minecraft:geometry"][0]["bones"][0]
    bone["parent"] = bone["name"]
    files[path] = json.dumps(data).encode()
    with pytest.raises(GateError, match="BONE PARENT CYCLE"):
        audit_source_files(files, (2, 42, 31))


def test_release_gate_rejects_malformed_localization_in_final_pack_audit():
    files = source_files()
    path = "Gravebound_RP/texts/en_US.lang"
    files[path] += b"## invalid heading\n"
    with pytest.raises(GateError, match="MALFORMED LANG ENTRY"):
        audit_source_files(files, (2, 42, 31))


def test_release_gate_rejects_unsafe_zip_paths(tmp_path):
    import zipfile
    archive = tmp_path / "unsafe.mcaddon"
    with zipfile.ZipFile(archive, "w") as z:
        z.writestr("../escape.txt", "bad")
        z.writestr("Gravebound_BP/manifest.json", "{}")
        z.writestr("Gravebound_RP/manifest.json", "{}")
    from tools.release_gate import audit_archive
    with pytest.raises(GateError, match="UNSAFE ZIP MEMBER PATH"):
        audit_archive(archive, (2, 42, 31))


def test_sound_definitions_live_in_bedrock_sounds_folder_and_resolve_audio():
    files = source_files()
    assert "Gravebound_RP/sounds/sound_definitions.json" in files
    assert "Gravebound_RP/sound_definitions.json" not in files
    audit_source_files(files, (2, 42, 31))


def test_release_gate_rejects_missing_sound_asset():
    files = source_files()
    path = "Gravebound_RP/sounds/sound_definitions.json"
    data = json.loads(files[path])
    data["sound_definitions"]["gravebound.spell_cast"]["sounds"][0]["name"] = "sounds/gravebound/does_not_exist"
    files[path] = json.dumps(data).encode()
    with pytest.raises(GateError, match="MISSING OR AMBIGUOUS SOUND ASSET"):
        audit_source_files(files, (2, 42, 31))


def test_release_gate_rejects_unreferenced_audio_asset():
    files = source_files()
    files["Gravebound_RP/sounds/gravebound/unregistered.ogg"] = b"OggS" + b"test"
    with pytest.raises(GateError, match="UNREFERENCED AUDIO ASSETS"):
        audit_source_files(files, (2, 42, 31))


def test_release_gate_requires_array_shaped_item_and_terrain_texture_paths():
    files = source_files()
    path = "Gravebound_RP/textures/item_texture.json"
    data = json.loads(files[path])
    first = next(iter(data["texture_data"]))
    data["texture_data"][first]["textures"] = data["texture_data"][first]["textures"][0]
    files[path] = json.dumps(data).encode()
    with pytest.raises(GateError, match="TEXTURE ATLAS PATHS MUST BE A NONEMPTY ARRAY"):
        audit_source_files(files, (2, 42, 31))


def test_release_gate_rejects_missing_texture_atlas_image():
    files = source_files()
    path = "Gravebound_RP/textures/terrain_texture.json"
    data = json.loads(files[path])
    first = next(iter(data["texture_data"]))
    data["texture_data"][first]["textures"] = ["textures/blocks/missing_texture"]
    files[path] = json.dumps(data).encode()
    with pytest.raises(GateError, match="MISSING TEXTURE ATLAS IMAGE"):
        audit_source_files(files, (2, 42, 31))


def test_release_gate_rejects_stale_startup_version_banner():
    files = source_files()
    path = "Gravebound_BP/scripts/main.js"
    source = files[path].decode("utf-8")
    source = source.replace("Rise of the Necromancer v2.42.31 initialized.", "Rise of the Necromancer v2.42.18 initialized.")
    files[path] = source.encode("utf-8")
    with pytest.raises(GateError, match="STARTUP VERSION BANNER MISMATCH"):
        audit_source_files(files, (2, 42, 31))


def test_current_pack_has_no_unsupported_variant_queries_or_empty_animations():
    files = source_files()
    for path, raw in files.items():
        if path.startswith("Gravebound_RP/entity/") and path.endswith(".entity.json"):
            assert b"query.is_variant" not in raw, path
    animations = json.loads(files["Gravebound_RP/animations/gravebound.animation.json"])
    empty = [name for name, body in animations["animations"].items() if not body.get("bones")]
    assert not empty, f"Animations have no bone tracks: {empty}"


def test_release_gate_rejects_texture_memory_over_budget():
    import struct

    files = source_files()
    source = next(
        raw for name, raw in files.items()
        if name.startswith("Gravebound_RP/textures/")
        and name.lower().endswith(".png")
        and len(raw) >= 24
        and struct.unpack(">II", raw[16:24]) == (1024, 1024)
    )
    # The optimized pack sits below the 140 MiB limit. Twelve additional
    # 1024x1024 RGBA textures must push it over the limit and block release.
    for index in range(12):
        files[f"Gravebound_RP/textures/__budget_test_{index}.png"] = source
    with pytest.raises(GateError, match="TEXTURE MEMORY BUDGET EXCEEDED"):
        audit_source_files(files, (2, 42, 31))
