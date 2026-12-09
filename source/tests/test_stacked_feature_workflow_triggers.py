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
