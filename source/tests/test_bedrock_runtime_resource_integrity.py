import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
RP=ROOT/"src"/"RP"

def test_bone_guard_geometry_and_animation_are_present_and_structurally_linked():
    geometry_files=sorted((RP/"models"/"entity").glob("bone_guard_*.geo.json"))
    assert len(geometry_files)==5
    animation=json.loads((RP/"animations"/"gravebound.animation.json").read_text(encoding="utf-8"))
    assert set(animation["animations"])=={"animation.bone_guard.idle","animation.bone_guard.walk"}
    for path in geometry_files:
        data=json.loads(path.read_text(encoding="utf-8"))
        bones={b["name"]:b for b in data["minecraft:geometry"][0]["bones"]}
        assert {"root","body","head","right_arm","left_arm","right_leg","left_leg","sword","shield"}<=set(bones)
        for bone in bones.values():
            if bone.get("parent"):
                assert bone["parent"] in bones
    assert all(animation["animations"][key]["bones"] for key in animation["animations"])

def test_client_entities_do_not_use_unsupported_is_variant_molang_query():
    for path in (RP/"entity").glob("*.entity.json"):
        assert "query.is_variant(" not in path.read_text(encoding="utf-8")
