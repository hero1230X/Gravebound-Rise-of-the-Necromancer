from pathlib import Path

PACKAGE_TOOL = Path(__file__).resolve().parents[1] / "tools" / "package_mcaddon.py"


def test_android_package_builder_targets_v2_42_30_and_is_safe_after_workflow_preparation():
    source = PACKAGE_TOOL.read_text(encoding="utf-8")
    assert 'OUT = ROOT / "dist" / "Gravebound_Rise_of_the_Necromancer_v2.42.30.mcaddon"' in source
    assert "EXPECTED = (2, 42, 30)" in source
    assert "from prepare_v2_42_30 import apply as apply_v230_fixes" in source
    assert 'if bp_version == EXPECTED and rp_version == EXPECTED:' in source
    assert 'apply_v230_fixes(ROOT)' in source
    assert "skipping duplicate legacy migrations" in source
