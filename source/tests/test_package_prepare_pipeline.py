from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import package_mcaddon


def make_source_tree(root: Path, version: list[int], banner_version: str) -> None:
    bp = root / "src" / "BP"
    rp = root / "src" / "RP"
    (bp / "scripts").mkdir(parents=True)
    rp.mkdir(parents=True)
    rp_uuid = "11111111-1111-4111-8111-111111111111"
    bp_manifest = {
        "header": {"uuid": "22222222-2222-4222-8222-222222222222", "version": version},
        "modules": [{"type": "data"}, {"type": "script"}],
        "dependencies": [{"uuid": rp_uuid, "version": version}],
    }
    rp_manifest = {
        "header": {"uuid": rp_uuid, "version": version},
        "modules": [{"type": "resources"}],
    }
    (bp / "manifest.json").write_text(json.dumps(bp_manifest), encoding="utf-8")
    (rp / "manifest.json").write_text(json.dumps(rp_manifest), encoding="utf-8")
    (bp / "scripts" / "main.js").write_text(
        f'console.warn("Rise of the Necromancer v{banner_version} initialized.");',
        encoding="utf-8",
    )


def test_package_builder_skips_repreparing_a_current_release(tmp_path, monkeypatch):
    make_source_tree(tmp_path, [2, 42, 31], "2.42.31")
    called = []
    monkeypatch.setattr(
        package_mcaddon,
        "PREPARERS",
        tuple(lambda root, index=index: called.append(index) for index in range(11)),
    )
    assert package_mcaddon.source_is_prepared(tmp_path)
    assert package_mcaddon.prepare_source(tmp_path) is False
    assert called == []


def test_package_builder_keeps_legacy_prepare_chain_for_older_source(tmp_path, monkeypatch):
    make_source_tree(tmp_path, [2, 42, 28], "2.42.28")
    called = []
    expected = [
        "apply_v217_fixes", "apply_v218_fixes", "apply_v221_fixes",
        "apply_v223_fixes", "apply_v224_fixes", "apply_v225_fixes",
        "apply_v226_fixes", "apply_v227_fixes", "apply_v228_fixes",
        "apply_v230_fixes", "apply_v231_fixes",
    ]
    monkeypatch.setattr(
        package_mcaddon,
        "PREPARERS",
        tuple(lambda root, name=name: called.append(name) for name in expected),
    )
    assert package_mcaddon.prepare_source(tmp_path) is True
    assert called == expected


def test_manifest_summary_reports_actual_bp_and_rp_versions():
    bp = {"header": {"version": [2, 42, 31]}}
    rp = {"header": {"version": [2, 42, 31]}}
    assert package_mcaddon.manifest_summary(bp, rp) == (
        "MANIFESTS: BP 2.42.31; RP 2.42.31; UUID dependency matched"
    )


def test_package_workflow_upload_path_matches_package_output():
    workflow = (ROOT.parent / ".github" / "workflows" / "package-gravebound.yml").read_text(
        encoding="utf-8"
    )
    marker = "- name: Upload installable add-on"
    assert workflow.count(marker) == 1
    upload_step = workflow.split(marker, 1)[1]
    path_line = next(
        line.strip() for line in upload_step.splitlines()
        if line.strip().startswith("path:")
    )
    upload_path = path_line.split(":", 1)[1].strip()
    expected_path = package_mcaddon.OUT.relative_to(ROOT.parent).as_posix()
    assert upload_path == expected_path

def test_current_bone_guard_pipeline_does_not_run_superseded_warden_texture_painter():
    packager = (ROOT / "tools" / "package_mcaddon.py").read_text(encoding="utf-8")
    assert "paint_thrall_texture_atlas" not in packager
    assert "paint_thrall_texture_atlases(RP)" not in packager
    for workflow in (
        ROOT.parent / ".github" / "workflows" / "package-gravebound.yml",
        ROOT.parent / ".github" / "workflows" / "source-validation.yml",
    ):
        content = workflow.read_text(encoding="utf-8")
        assert "paint_thrall_texture_atlas.py" not in content
