from pathlib import Path
from PIL import Image, ImageStat

ROOT = Path(__file__).resolve().parents[1]
RP = ROOT / "src" / "RP"


def test_warden_atlas_uses_the_shared_dark_fantasy_faction_palette():
    path = RP / "textures" / "entity" / "warden" / "warden_base.png"
    with Image.open(path) as source:
        assert source.size == (256, 256)
        image = source.convert("RGB")
        for y in range(4):
            for x in range(4):
                tile = image.crop((x * 64, y * 64, (x + 1) * 64, (y + 1) * 64))
                assert sum(ImageStat.Stat(tile).stddev) / 3 > 2.0, f"material tile {x},{y} is flat"

        # The first row is charcoal, forged iron, dark iron and dusk-woven cloth.
        expected = ((37, 40, 43), (69, 73, 75), (48, 53, 57), (81, 67, 74))
        for x, color in enumerate(expected):
            mean = ImageStat.Stat(image.crop((x * 64, 0, (x + 1) * 64, 64))).mean
            assert all(abs(mean[i] - color[i]) < 25 for i in range(3)), (x, mean, color)
        # The violet tiles remain accents rather than dominating the body materials.
        soul_mean = ImageStat.Stat(image.crop((128, 64, 192, 128))).mean
        charcoal_mean = ImageStat.Stat(image.crop((0, 0, 64, 64))).mean
        assert soul_mean[0] > charcoal_mean[0] and soul_mean[2] > charcoal_mean[2]
