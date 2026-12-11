import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
RP=ROOT/"src"/"RP"

def test_bone_guard_geometry_and_animation_are_present_and_structurally_linked():
    geometry_files=sorted((RP/"models"/"entity").glob("bone_guard_*.geo.json"))
    assert len(geometry_files)==5
    animation=json.loads((RP/"animations"/"gravebound.animation.json").read_text(encoding="utf-8"))
    assert {"animation.bone_guard.idle","animation.bone_guard.walk"}<=set(animation["animations"])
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


def test_all_geometry_locators_have_explicit_offset_and_rotation():
    for path in (RP/"models"/"entity").glob("*.geo.json"):
        data=json.loads(path.read_text(encoding="utf-8"))
        for geometry in data.get("minecraft:geometry",[]):
            for bone in geometry.get("bones",[]):
                for name,locator in bone.get("locators",{}).items():
                    assert "offset" in locator,(path.name,bone["name"],name)
                    assert "rotation" in locator,(path.name,bone["name"],name)
                    assert len(locator["offset"])==3,(path.name,bone["name"],name)
                    assert len(locator["rotation"])==3,(path.name,bone["name"],name)
