import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
RP=ROOT/'src'/'RP'
def test_bone_archer_bow_parts_follow_bow_arm_in_every_form():
    for filename in ('bone_archer.geo.json','bone_archer_evolution.geo.json'):
        data=json.loads((RP/'models'/'entity'/filename).read_text(encoding='utf-8'))
        assert data['minecraft:geometry'], filename
        for form in data['minecraft:geometry']:
            bones={b['name']:b for b in form.get('bones',[])}
            for name in ('oathbow_stave','bowstring','drawn_arrow'):
                if name in bones:
                    assert bones[name].get('parent')=='arm_bow', f"{filename}:{form['description']['identifier']}:{name}"
    builder=(ROOT/'tools'/'build_bone_archer_revenant_line.py').read_text(encoding='utf-8')
    for name,pivot in (('oathbow_stave','(-12,27,-8)'),('bowstring','(-12,27,-7)'),('drawn_arrow','(-7,31,-12)')):
        assert f"self.bone('{name}',{pivot},'arm_bow')" in builder


def test_bone_archer_animation_tracks_resolve_against_the_actual_rig():
    animations=json.loads((RP/'animations'/'gravebound.animation.json').read_text(encoding='utf-8'))['animations']
    for filename in ('bone_archer.geo.json','bone_archer_evolution.geo.json'):
        data=json.loads((RP/'models'/'entity'/filename).read_text(encoding='utf-8'))
        for form in data['minecraft:geometry']:
            bones={b['name'] for b in form.get('bones',[])}
            for key in ('idle','move','attack','hurt'):
                animation=animations[f'animation.gravebound.bone_archer.{key}']
                missing=set(animation.get('bones',{}))-bones
                assert not missing, f"{form['description']['identifier']} / {key}: missing {sorted(missing)}"


def test_all_tier_and_doctrine_aliases_use_the_unified_animated_bow_rig():
    client=json.loads((RP/'entity'/'bone_archer.entity.json').read_text(encoding='utf-8'))['minecraft:client_entity']['description']
    for alias,geometry in client['geometry'].items():
        if alias.startswith('evolution_'):
            continue
        assert geometry=='geometry.gravebound.bone_archer', f'{alias} still routes to a legacy incompatible rig'
