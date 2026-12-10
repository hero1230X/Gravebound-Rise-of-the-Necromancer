import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
RP=ROOT/'src'/'RP'

def test_every_geometry_locator_has_required_rotation():
    for path in (RP/'models'/'entity').glob('*.geo.json'):
        data=json.loads(path.read_text(encoding='utf-8'))
        for geometry in data.get('minecraft:geometry',[]):
            for bone in geometry.get('bones',[]):
                for name,locator in bone.get('locators',{}).items():
                    if isinstance(locator,dict):
                        rotation=locator.get('rotation')
                        assert isinstance(rotation,list) and len(rotation)==3, (path.name,geometry['description']['identifier'],bone['name'],name,locator)
                    else:
                        # Bedrock also accepts the compact [x, y, z] locator form.
                        assert isinstance(locator,list) and len(locator)==3, (path.name,geometry['description']['identifier'],bone['name'],name,locator)

def test_animation_entries_do_not_contain_empty_bone_maps():
    data=json.loads((RP/'animations'/'gravebound.animation.json').read_text(encoding='utf-8'))
    for name,animation in data.get('animations',{}).items():
        assert animation.get('bones') != {}, name

def test_client_entities_do_not_use_unsupported_is_variant_molang_query():
    for path in (RP/'entity').glob('*.entity.json'):
        source=path.read_text(encoding='utf-8')
        assert 'query.is_variant(' not in source, path.name

def test_thrall_animation_tracks_match_its_current_geometry_rig():
    client=json.loads((RP/'entity'/'skeletal_thrall.entity.json').read_text(encoding='utf-8'))['minecraft:client_entity']['description']
    animations=json.loads((RP/'animations'/'gravebound.animation.json').read_text(encoding='utf-8'))['animations']
    geometry_id=client['geometry']['default']
    geometry=None
    for path in (RP/'models'/'entity').glob('*.geo.json'):
        geometry=next((g for g in json.loads(path.read_text(encoding='utf-8'))['minecraft:geometry'] if g['description']['identifier']==geometry_id),None)
        if geometry: break
    assert geometry, geometry_id
    available={bone['name'] for bone in geometry['bones']}
    for animation_id in client['animations'].values():
        missing=set((animations[animation_id].get('bones') or {}))-available
        assert not missing, (animation_id,sorted(missing))
    assert {'vertebral_sled','skull_maw','forelimb_left','forelimb_right','hindlimb_left','hindlimb_right'}.issubset(available)
