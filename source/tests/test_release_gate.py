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


def test_current_prepared_source_passes_the_release_gate():
    stats = audit_source_files(source_files(), (2, 42, 25))
    assert stats["client_entities"] >= 20
    assert stats["geometry_ids"] >= stats["client_entities"]


def test_release_gate_rejects_unsupported_is_attacking_query():
    files = source_files()
    path = "Gravebound_RP/entity/crypt_stalker.entity.json"
    data = json.loads(files[path])
    animate = data["minecraft:client_entity"]["description"]["scripts"]["animate"]
    animate.append({"animation.gravebound.crypt_stalker.attack": "query.is_attacking"})
    files[path] = json.dumps(data).encode()
    with pytest.raises(GateError, match="UNSUPPORTED MOLANG QUERY"):
        audit_source_files(files, (2, 42, 25))


def test_release_gate_rejects_missing_geometry():
    files = source_files()
    path = "Gravebound_RP/entity/crypt_stalker.entity.json"
    data = json.loads(files[path])
    data["minecraft:client_entity"]["description"]["geometry"]["default"] = "geometry.gravebound:missing"
    files[path] = json.dumps(data).encode()
    with pytest.raises(GateError, match="MISSING CLIENT GEOMETRY"):
        audit_source_files(files, (2, 42, 24))


def test_release_gate_rejects_missing_texture():
    files = source_files()
    path = "Gravebound_RP/entity/crypt_stalker.entity.json"
    data = json.loads(files[path])
    data["minecraft:client_entity"]["description"]["textures"]["default"] = "textures/entity/not_a_real_texture"
    files[path] = json.dumps(data).encode()
    with pytest.raises(GateError, match="MISSING CLIENT TEXTURE"):
        audit_source_files(files, (2, 42, 24))


def test_release_gate_rejects_duplicate_geometry_identifiers():
    files = source_files()
    path = next(n for n in files if n.startswith("Gravebound_RP/models/entity/") and n.endswith(".json"))
    data = json.loads(files[path])
    first = data["minecraft:geometry"][0]
    data["minecraft:geometry"].append(first)
    files[path] = json.dumps(data).encode()
    with pytest.raises(GateError, match="DUPLICATE GEOMETRY IDENTIFIER"):
        audit_source_files(files, (2, 42, 24))

def test_release_gate_accepts_supported_attack_time_variable():
    files = source_files()
    path = "Gravebound_RP/entity/crypt_stalker.entity.json"
    data = json.loads(files[path])
    animate = data["minecraft:client_entity"]["description"]["scripts"]["animate"]
    animate.append({"attack": "variable.attack_time > 0.0"})
    files[path] = json.dumps(data).encode()
    audit_source_files(files, (2, 42, 25))
