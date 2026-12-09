from pathlib import Path

import pytest


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize(
    "workflow",
    (
        ".github/workflows/source-validation.yml",
        ".github/workflows/package-gravebound.yml",
    ),
)
def test_ci_workflows_accept_stacked_feature_pull_requests(workflow: str) -> None:
    workflow_text = (REPOSITORY_ROOT / workflow).read_text(encoding="utf-8")
    expected_trigger = '  pull_request:\n    branches: [main, "feature/**"]'
    assert expected_trigger in workflow_text, (
        f"{workflow} must validate pull requests targeting main and feature branches"
    )


@pytest.mark.parametrize(
    "legacy_texture",
    (
        "source/src/RP/textures/entity/bone_archer.png",
        "source/src/RP/textures/entity/variants/bone_archer_champion.png",
        "source/src/RP/textures/entity/variants/bone_archer_elite.png",
        "source/src/RP/textures/entity/variants/bone_archer_legendary.png",
    ),
)
def test_obsolete_bone_archer_textures_are_not_packaged(legacy_texture: str) -> None:
    assert not (REPOSITORY_ROOT / legacy_texture).exists(), (
        f"Unreferenced legacy texture must not ship: {legacy_texture}"
    )
