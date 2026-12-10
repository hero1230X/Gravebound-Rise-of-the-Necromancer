#!/usr/bin/env python3
"""Reduce the packaged resource-pack texture footprint without changing source art."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from PIL import Image

# These are the exact 31 paths reported as unlinked by Mojang Creator Tools
# for the current prepared resource pack. Each is rechecked against all text
# assets at build time; a newly referenced file is retained automatically.
UNUSED_TEXTURES = (
    "entity/archlich_forms/corrupted.png",
    "entity/archlich_forms/spectral.png",
    "entity/crypt_chariot_forms/corrupted.png",
    "entity/crypt_chariot_forms/spectral.png",
    "entity/crypt_guardian.png",
    "entity/crypt_stalker.png",
    "entity/dread_cavalier_forms/corrupted.png",
    "entity/dread_cavalier_forms/spectral.png",
    "entity/grave_arcanist_forms/corrupted.png",
    "entity/grave_arcanist_forms/spectral.png",
    "entity/grave_lancer_forms/corrupted.png",
    "entity/grave_lancer_forms/spectral.png",
    "entity/plague_hierophant_forms/corrupted.png",
    "entity/plague_hierophant_forms/spectral.png",
    "entity/skeletal_thrall.png",
    "entity/soul_reaver_forms/corrupted.png",
    "entity/soul_reaver_forms/spectral.png",
    "entity/soulweaver_forms/corrupted.png",
    "entity/soulweaver_forms/spectral.png",
    "entity/variants/crypt_guardian_champion.png",
    "entity/variants/crypt_guardian_elite.png",
    "entity/variants/crypt_guardian_legendary.png",
    "entity/variants/crypt_stalker_champion.png",
    "entity/variants/crypt_stalker_elite.png",
    "entity/variants/crypt_stalker_legendary.png",
    "entity/variants/skeletal_thrall_champion.png",
    "entity/variants/skeletal_thrall_elite.png",
    "entity/variants/skeletal_thrall_legendary.png",
    "entity/variants/wraith_champion.png",
    "entity/variants/wraith_elite.png",
    "entity/variants/wraith_legendary.png",
)

# Keep a margin below the published 150 MiB Tier 1 cap instead of targeting
# the limit itself. This is a texture-memory estimate (width * height * 4).
TEXTURE_MEMORY_BUDGET = 140 * 1024 * 1024
TARGET_VARIANT_SIZE = (512, 512)
TEXT_EXTENSIONS = {
    ".json", ".lang", ".material", ".js", ".txt", ".mcmeta",
    ".fsh", ".vsh", ".vert", ".frag",
}


def _reference_corpus(rp: Path) -> str:
    """Read pack text assets once; avoid thousands of repeated file opens."""
    chunks = []
    for path in rp.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in TEXT_EXTENSIONS:
            continue
        try:
            chunks.append(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError):
            continue
    return "\\n".join(chunks)


def _referenced(reference_corpus: str, relative_texture: str) -> bool:
    """Look for a complete texture path, with or without its .png suffix."""
    stem = Path(relative_texture).with_suffix("").as_posix()
    candidates = (stem, stem + ".png")
    return any(
        re.search(
            r"(?<![A-Za-z0-9_./-])" + re.escape(candidate) + r"(?![A-Za-z0-9_./-])",
            reference_corpus,
        )
        for candidate in candidates
    )


def _memory_bytes(texture_root: Path) -> int:
    total = 0
    for path in texture_root.rglob("*.png"):
        with Image.open(path) as image:
            width, height = image.size
        total += width * height * 4
    return total


def enforce_texture_budget(memory_bytes: int) -> None:
    if memory_bytes > TEXTURE_MEMORY_BUDGET:
        raise ValueError(
            "Resource-pack texture memory exceeds the "
            f"{TEXTURE_MEMORY_BUDGET}-byte build budget: {memory_bytes} bytes"
        )


def optimize_resource_textures(rp: Path) -> dict:
    rp = Path(rp)
    texture_root = rp / "textures"
    if not texture_root.is_dir():
        raise FileNotFoundError(f"Resource-pack texture directory not found: {texture_root}")

    before = _memory_bytes(texture_root)
    reference_corpus = _reference_corpus(rp)
    removed = []
    retained = []
    for relative in UNUSED_TEXTURES:
        path = texture_root / relative
        if not path.is_file():
            continue
        if _referenced(reference_corpus, "textures/" + relative):
            retained.append(relative)
            continue
        path.unlink()
        removed.append(relative)

    resized = []
    variants = texture_root / "entity" / "variants"
    if variants.is_dir():
        for path in sorted(variants.glob("*.png")):
            relative = path.relative_to(texture_root).as_posix()
            if not _referenced(reference_corpus, "textures/" + relative):
                continue
            with Image.open(path) as image:
                if image.size != (1024, 1024):
                    continue
                converted = image.resize(TARGET_VARIANT_SIZE, Image.Resampling.NEAREST)
                converted.save(path, format="PNG", optimize=True)
            resized.append(relative)

    after = _memory_bytes(texture_root)
    enforce_texture_budget(after)
    result = {
        "texture_memory_before_bytes": before,
        "texture_memory_after_bytes": after,
        "texture_memory_after_mib": round(after / (1024 * 1024), 2),
        "removed_unreferenced_textures": len(removed),
        "retained_referenced_candidates": len(retained),
        "resized_referenced_variant_textures": len(resized),
    }
    print("RESOURCE TEXTURE OPTIMIZATION:", result)
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rp", type=Path, required=True, help="Resource Pack root")
    args = parser.parse_args()
    optimize_resource_textures(args.rp)


if __name__ == "__main__":
    main()
