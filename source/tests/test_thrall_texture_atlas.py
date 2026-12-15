from pathlib import Path
from PIL import Image, ImageStat
ROOT=Path(__file__).resolve().parents[1]
RP=ROOT/'src'/'RP'
def test_thrall_atlases_are_uv_aligned_detailed_material_textures():
    for style in ('standard','spectral','royal','corrupted'):
        path=RP/'textures'/'entity'/'remodel_low_tier'/f'skeletal_thrall_{style}.png'
        with Image.open(path) as source:
            assert source.size==(256,256), f'{style} atlas must remain 256x256'
            image=source.convert('RGB')
            for y in range(4):
                for x in range(4):
                    tile=image.crop((x*64,y*64,(x+1)*64,(y+1)*64))
                    assert sum(ImageStat.Stat(tile).stddev)/3>3.0, f'{style} tile {x},{y} is still a flat swatch'
    standard=Image.open(RP/'textures'/'entity'/'remodel_low_tier'/'skeletal_thrall_standard.png').convert('RGB')
    spectral=Image.open(RP/'textures'/'entity'/'remodel_low_tier'/'skeletal_thrall_spectral.png').convert('RGB')
    assert standard.tobytes()!=spectral.tobytes(), 'evolution atlases must have distinct accents'
