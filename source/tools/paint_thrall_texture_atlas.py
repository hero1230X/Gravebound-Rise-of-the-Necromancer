#!/usr/bin/env python3
"""Generate the shared Gravebound Warden material atlas from the faction palette."""
from __future__ import annotations

from pathlib import Path
from PIL import Image, ImageDraw

PALETTE = [
    ("charcoal", (37, 40, 43)),
    ("iron", (69, 73, 75)),
    ("dark_iron", (48, 53, 57)),
    ("cloth", (81, 67, 74)),
    ("bronze", (121, 100, 71)),
    ("leather", (73, 55, 44)),
    ("soul", (137, 86, 181)),
    ("soul_dark", (54, 35, 68)),
    ("edge", (96, 101, 101)),
    ("shadow", (20, 23, 27)),
    ("cloth_lining", (60, 49, 55)),
    ("bronze_dark", (76, 61, 44)),
    ("stitch", (111, 88, 72)),
    ("rune", (169, 119, 210)),
    ("iron_light", (105, 111, 111)),
    ("black", (14, 16, 20)),
]


def _shade(color: tuple[int, int, int], factor: float) -> tuple[int, int, int, int]:
    return tuple(max(0, min(255, int(value * factor))) for value in color) + (255,)


def make_atlas() -> Image.Image:
    atlas = Image.new("RGBA", (256, 256), (0, 0, 0, 255))
    for index, (name, base) in enumerate(PALETTE):
        x0, y0 = (index % 4) * 64, (index // 4) * 64
        tile = Image.new("RGBA", (64, 64), base + (255,))
        draw = ImageDraw.Draw(tile)
        highlight, shadow = _shade(base, 1.25), _shade(base, 0.58)

        if name in {"charcoal", "dark_iron", "edge", "shadow", "black"}:
            for y in range(8, 64, 12):
                draw.line((2, y, 62, y - 1), fill=highlight, width=1)
                draw.line((2, y + 1, 62, y), fill=shadow, width=1)
            for x, y in ((8, 8), (54, 10), (10, 53), (54, 54), (32, 31)):
                draw.rectangle((x - 1, y - 1, x + 1, y + 1), fill=shadow)
                draw.point((x - 1, y - 1), fill=highlight)
        elif name in {"iron", "iron_light"}:
            for y in range(5, 64, 8):
                draw.line((2, y, 62, y), fill=highlight, width=1)
            for x, y in ((8, 8), (55, 8), (8, 55), (55, 55), (32, 31)):
                draw.ellipse((x - 2, y - 2, x + 2, y + 2), fill=shadow, outline=highlight)
            for y in range(12, 64, 16):
                draw.line((8, y, 20, y - 1), fill=shadow, width=1)
        elif name in {"cloth", "cloth_lining"}:
            for y in range(2, 64, 4):
                draw.line((2, y, 62, y), fill=highlight, width=1)
            for x in range(3, 64, 5):
                draw.line((x, 2, x, 62), fill=shadow, width=1)
            draw.line((4, 2, 4, 61), fill=highlight, width=1)
        elif name in {"bronze", "bronze_dark"}:
            draw.rectangle((3, 3, 60, 60), outline=shadow, width=2)
            draw.rectangle((6, 6, 57, 57), outline=highlight, width=1)
            for x, y in ((10, 10), (53, 10), (10, 53), (53, 53)):
                draw.rectangle((x - 2, y - 2, x + 2, y + 2), fill=shadow, outline=highlight)
            draw.line((8, 32, 56, 32), fill=highlight, width=1)
        elif name in {"leather", "stitch"}:
            for y in range(7, 64, 8):
                draw.line((4, y, 60, y - 1), fill=highlight, width=1)
                for x in range(7, 60, 8):
                    draw.point((x, y + 2), fill=shadow)
            draw.line((3, 3, 3, 60), fill=shadow, width=1)
        else:
            for x, y in ((32, 8), (8, 32), (56, 32), (32, 56)):
                draw.line((32, 32, x, y), fill=highlight, width=2)
            draw.ellipse((22, 22, 42, 42), outline=shadow, width=2)
            draw.line((32, 15, 32, 49), fill=highlight, width=1)
            draw.line((15, 32, 49, 32), fill=shadow, width=1)

        atlas.alpha_composite(tile, (x0, y0))
    return atlas


def paint(root: Path) -> Path:
    path = root / "textures" / "entity" / "warden" / "warden_base.png"
    path.parent.mkdir(parents=True, exist_ok=True)
    make_atlas().save(path, optimize=True, compress_level=9)
    return path


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--rp", type=Path, required=True)
    args = parser.parse_args()
    print(paint(args.rp))
