import json
from pathlib import Path
import pytest
from tools.check_mct_report import inspect_report


def write_report(path, *, errors=0, warnings=0, recommendations=0, items=None):
    items = list(items) if items is not None else []
    if not any(item.get("type") == "testPass" for item in items):
        items.append({"type": "testPass", "generatorId": "TEST", "message": "Validation completed"})
    path.write_text(json.dumps({
        "schemaVersion": "1.0.0",
        "command": "validate",
        "projects": [{"name": "test", "items": items}],
        "errors": errors,
        "warnings": warnings,
        "recommendations": recommendations,
    }), encoding="utf-8")


def test_mct_report_passes_with_no_errors_or_warnings(tmp_path, capsys):
    path = tmp_path / "report.json"
    write_report(path)
    inspect_report(path)
    assert "errors=0 warnings=0" in capsys.readouterr().out


def test_mct_report_accepts_only_explicitly_reviewed_warning_baseline(tmp_path):
    path = tmp_path / "report.json"
    write_report(path, warnings=1, items=[
        {"type": "warning", "generatorId": "JSONF", "path": "/behavior_packs/Gravebound_BP/entities/abyssal_colossus.json",
         "message": "At minecraft:entity.component_groups.gravebound:champion.minecraft:attack.damage, value 77 is above maximum value 50."},
    ])
    inspect_report(path)


def test_mct_report_rejects_unlinked_texture_after_asset_cleanup(tmp_path):
    path = tmp_path / "report.json"
    write_report(path, warnings=1, items=[
        {"type": "warning", "generatorId": "UNLINK",
         "path": "/resource_packs/Gravebound_RP/textures/entity/archlich_forms/corrupted.png",
         "message": "Texture does not have any items in this pack that are using this."},
    ])
    with pytest.raises(ValueError, match="unapproved warning"):
        inspect_report(path)


def test_mct_report_rejects_unreviewed_warning(tmp_path):
    path = tmp_path / "report.json"
    write_report(path, warnings=1, items=[{"type": "warning", "generatorId": "UNKNOWN", "message": "new warning"}])
    with pytest.raises(ValueError, match="unapproved warning"):
        inspect_report(path)


def test_mct_report_rejects_texture_memory_growth(tmp_path):
    path = tmp_path / "report.json"
    write_report(path, warnings=1, items=[{
        "type": "warning", "generatorId": "TEXTUREIMAGE",
        "message": "Total texture memory exceeds budget for tier 0",
        "data": 284083201,
    }])
    with pytest.raises(ValueError, match="unapproved warning"):
        inspect_report(path)


def test_mct_report_rejects_unapproved_boss_damage_warning(tmp_path):
    path = tmp_path / "report.json"
    write_report(path, warnings=1, items=[{
        "type": "warning", "generatorId": "JSONF",
        "path": "/behavior_packs/Gravebound_BP/entities/abyssal_colossus.json",
        "message": "At minecraft:entity.components.minecraft:attack.damage, value 78 is above maximum value 50.",
    }])
    with pytest.raises(ValueError, match="unapproved warning"):
        inspect_report(path)


def test_mct_report_rejects_reported_error(tmp_path):
    path = tmp_path / "report.json"
    write_report(path, errors=1, items=[{"type": "error", "generatorId": "BAD", "message": "broken"}])
    with pytest.raises(ValueError, match="found 1 error"):
        inspect_report(path)


def test_mct_report_rejects_test_fail_even_if_error_counter_is_zero(tmp_path):
    path = tmp_path / "report.json"
    write_report(path, items=[{"type": "testFail", "generatorId": "BAD", "message": "failed rule"}])
    with pytest.raises(ValueError, match="found 1 error"):
        inspect_report(path)


def test_mct_report_rejects_empty_project_list(tmp_path):
    path = tmp_path / "report.json"
    path.write_text(json.dumps({"schemaVersion": "1.0.0", "command": "validate", "projects": [], "errors": 0}), encoding="utf-8")
    with pytest.raises(ValueError, match="did not validate any projects"):
        inspect_report(path)


def test_mct_report_rejects_unapproved_recommendation(tmp_path):
    path = tmp_path / "report.json"
    write_report(path, recommendations=1, items=[{
        "type": "recommendation", "generatorId": "ENTITYTYPE",
        "path": "/behavior_packs/Gravebound_BP/entities/new_boss.json",
        "message": "Behavior pack entity type format version (1.20.0) has a lower minor version number compared to the current version or the previous current minor version",
    }])
    with pytest.raises(ValueError, match="unapproved recommendation"):
        inspect_report(path)


def test_mct_report_accepts_exactly_reviewed_recommendation(tmp_path):
    path = tmp_path / "report.json"
    write_report(path, recommendations=1, items=[{
        "type": "recommendation", "generatorId": "ENTITYTYPE",
        "path": "/behavior_packs/Gravebound_BP/entities/abyssal_colossus.json",
        "message": "Behavior pack entity type format version (1.20.0) has a lower minor version number compared to the current version or the previous current minor version",
    }])
    inspect_report(path)


def test_mct_report_rejects_recommendation_summary_mismatch(tmp_path):
    path = tmp_path / "report.json"
    write_report(path, recommendations=1)
    with pytest.raises(ValueError, match="recommendation summary does not match"):
        inspect_report(path)
