from __future__ import annotations
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
RP=ROOT/"src"/"RP"
TOOLS=ROOT/"tools"

def test_reset_branch_contains_no_geometry_definitions():
    assert not list((RP/"models"/"entity").rglob("*.geo.json"))

def test_legacy_geometry_generators_and_source_archive_are_absent():
    forbidden=[
        "build_approved_creature_models.py","build_bone_archer_pilot.py",
        "build_bone_archer_revenant_line.py","build_gravebound_second_wave.py",
        "build_gravebound_warbound_court.py","rebuild_bone_archer_standard.py",
        "remodel_low_tier_batch.py","prepare_v2_42_29.py",
    ]
    for name in forbidden:
        assert not (TOOLS/name).exists(), name
    assert not list(ROOT.parent.glob("*_Source.zip"))

def test_legacy_animation_bone_tracks_are_cleared():
    data=json.loads((RP/"animations"/"gravebound.animation.json").read_text(encoding="utf-8"))
    assert data.get("animations")=={}

def test_all_client_entities_are_unmapped_for_new_geometry_and_animations():
    for path in (RP/"entity").glob("*.entity.json"):
        desc=json.loads(path.read_text(encoding="utf-8"))["minecraft:client_entity"]["description"]
        assert "geometry" not in desc, path.name
        assert "animations" not in desc, path.name
        assert "animation_controllers" not in desc, path.name
        assert "render_controllers" not in desc, path.name
        assert not desc.get("scripts",{}).get("animate"), path.name
