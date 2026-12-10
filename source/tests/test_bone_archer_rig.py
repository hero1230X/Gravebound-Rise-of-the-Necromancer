import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
RP=ROOT/'src'/'RP'
BOW_MODELS=(
    'bone_archer.geo.json',
    'bone_archer_evolution.geo.json',
    'bone_archer_elite.geo.json',
    'bone_archer_champion.geo.json',
    'bone_archer_legendary.geo.json',
    'bone_archer_champion_soul_sniper.geo.json',
    'bone_archer_legendary_soul_sniper.geo.json',
    'bone_archer_champion_bone_ballista.geo.json',
    'bone_archer_legendary_bone_ballista.geo.json',
)

def test_bone_archer_bow_parts_follow_bow_arm_in_every_form():
    for filename in BOW_MODELS:
        data=json.loads((RP/'models'/'entity'/filename).read_text(encoding='utf-8'))
        assert data['minecraft:geometry'], filename
        for form in data['minecraft:geometry']:
            bones={b['name']:b for b in form.get('bones',[])}
            for name in ('oathbow_stave','bowstring','drawn_arrow'):
                assert name in bones, f"{filename}:{form['description']['identifier']}:{name}"
                assert bones[name].get('parent')=='arm_bow', f"{filename}:{form['description']['identifier']}:{name}"

def test_bone_archer_animations_only_target_existing_rig_bones():
    animation=json.loads((RP/'animations'/'gravebound.animation.json').read_text(encoding='utf-8'))['animations']
    client=json.loads((RP/'entity'/'bone_archer.entity.json').read_text(encoding='utf-8'))['minecraft:client_entity']['description']
    geometry_ids=set(client['geometry'].values())
    geometry_by_id={}
    for path in (RP/'models'/'entity').glob('*.geo.json'):
        for form in json.loads(path.read_text(encoding='utf-8'))['minecraft:geometry']:
            geometry_by_id[form['description']['identifier']]={b['name'] for b in form.get('bones',[])}
    for geometry_id in geometry_ids:
        assert geometry_id in geometry_by_id, geometry_id
        available=geometry_by_id[geometry_id]
        for animation_id in client['animations'].values():
            missing=set((animation.get('bones') or {}))-available
            assert not missing, (geometry_id,animation_id,sorted(missing))

def test_bone_archer_builder_keeps_bow_attached_to_bow_arm_and_current_rig():
    builder=(ROOT/'tools'/'build_bone_archer_revenant_line.py').read_text(encoding='utf-8')
    for name,pivot in (
        ('oathbow_stave','(-12,27,-8)'),
        ('bowstring','(-12,27,-7)'),
        ('drawn_arrow','(-7,31,-12)'),
    ):
        assert f"self.bone('{name}',{pivot},'arm_bow')" in builder
    assert 'RANK_FORMS=' in builder
    for obsolete in ('spine_lattice','beak_mask','bow_frame','shoulder_quill','stilt_leg_left','hook_arm','draw_arm'):
        assert obsolete not in builder
