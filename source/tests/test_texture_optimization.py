"""Tests for safe, deterministic resource-pack texture optimization."""
from pathlib import Path

from PIL import Image
import pytest

from tools.optimize_resource_textures import (
    TEXTURE_MEMORY_BUDGET,
    enforce_texture_budget,
    optimize_resource_textures,
)


def _png(path: Path, size: tuple[int, int]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGBA", size, (180, 80, 40, 255)).save(path, format="PNG")


def test_optimizer_resizes_only_referenced_large_variant_and_removes_confirmed_orphan(tmp_path):
    rp = tmp_path / "Gravebound_RP"
    active = rp / "textures/entity/variants/example_champion.png"
    orphan = rp / "textures/entity/crypt_guardian.png"
    referenced_candidate = rp / "textures/entity/crypt_stalker.png"
    _png(active, (1024, 1024))
    _png(orphan, (64, 64))
    _png(referenced_candidate, (64, 64))

    entity_dir = rp / "entity"
    entity_dir.mkdir(parents=True)
    (entity_dir / "example.entity.json").write_text(
        '{"textures":{"champion":"textures/entity/variants/example_champion"}}',
        encoding="utf-8",
    )
    (entity_dir / "legacy.entity.json").write_text(
        '{"textures":{"stalker":"textures/entity/crypt_stalker"}}',
        encoding="utf-8",
    )

    result = optimize_resource_textures(rp)

    with Image.open(active) as image:
        assert image.size == (512, 512)
    assert not orphan.exists()
    assert referenced_candidate.exists()
    assert result["resized_referenced_variant_textures"] == 1
    assert result["removed_unreferenced_textures"] == 1
    assert result["retained_referenced_candidates"] == 1
    assert result["texture_memory_after_bytes"] < result["texture_memory_before_bytes"]


def test_texture_budget_fails_closed_above_140_mib():
    with pytest.raises(ValueError, match="exceeds the"):
        enforce_texture_budget(TEXTURE_MEMORY_BUDGET + 1)


def test_texture_budget_accepts_exact_limit():
    enforce_texture_budget(TEXTURE_MEMORY_BUDGET)
