import json
from pathlib import Path
import pytest
from tools.check_mct_report import inspect_report


def write_report(path, *, errors=0, warnings=0, items=None):
    path.write_text(json.dumps({
        "schemaVersion": "1.0.0",
        "command": "validate",
        "projects": [{"name": "test", "items": items or []}],
        "errors": errors,
        "warnings": warnings,
        "recommendations": 0,
    }), encoding="utf-8")


def test_mct_report_passes_only_with_zero_errors(tmp_path, capsys):
    path = tmp_path / "report.json"
    write_report(path, warnings=3, items=[{"type": "warning", "generatorId": "W"}])
    inspect_report(path)
    assert "CREATOR TOOLS GATE PASSED" not in capsys.readouterr().out


def test_mct_report_rejects_reported_error(tmp_path):
    path = tmp_path / "report.json"
    write_report(path, errors=1, items=[{"type": "error", "generatorId": "BAD", "message": "broken"}])
    with pytest.raises(ValueError, match="blocking error"):
        inspect_report(path)


def test_mct_report_rejects_test_fail_even_if_error_counter_is_zero(tmp_path):
    path = tmp_path / "report.json"
    write_report(path, items=[{"type": "testFail", "generatorId": "BAD", "message": "failed rule"}])
    with pytest.raises(ValueError, match="blocking error"):
        inspect_report(path)


def test_mct_report_rejects_empty_project_list(tmp_path):
    path = tmp_path / "report.json"
    path.write_text(json.dumps({"command": "validate", "projects": [], "errors": 0}), encoding="utf-8")
    with pytest.raises(ValueError, match="did not validate any projects"):
        inspect_report(path)
