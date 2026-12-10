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
    make_source_tree(tmp_path, [2, 42, 30], "2.42.30")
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
        "apply_v229_fixes", "apply_v230_fixes",
    ]
    monkeypatch.setattr(
        package_mcaddon,
        "PREPARERS",
        tuple(lambda root, name=name: called.append(name) for name in expected),
    )
    assert package_mcaddon.prepare_source(tmp_path) is True
    assert called == expected
