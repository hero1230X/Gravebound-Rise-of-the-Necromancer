import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
BP=ROOT/'src'/'BP'
ALLIED={
    'skeletal_thrall','bone_archer','grave_knight','wraith','crypt_guardian','death_knight',
    'soul_colossus','eclipse_abomination','grave_seraph','crypt_king','hollow_king','abyssal_colossus'
}
HOSTILE={'ashen_revenant','crypt_stalker','soul_devourer','void_revenant'}

def load_entity(name):
    return json.loads((BP/'entities'/f'{name}.json').read_text(encoding='utf-8'))['minecraft:entity']

def test_summoned_allies_are_owner_bound_and_do_not_retaliate_against_owner():
    for name in ALLIED:
        ent=load_entity(name)
        comps=ent['components']
        assert 'minecraft:tameable' in comps, name
        assert 'minecraft:behavior.hurt_by_target' not in comps, name
        assert 'gravebound:follow_owner' in ent['component_groups'], name
        assert 'minecraft:behavior.follow_owner' in ent['component_groups']['gravebound:follow_owner'], name
        assert 'gravebound:enable_follow_owner' in ent['events'], name
        assert 'gravebound:disable_follow_owner' in ent['events'], name
        assert any(any(y.get('test')=='is_family' and y.get('value')=='monster' for y in x.get('filters',{}).get('any_of',[])) or x.get('filters',{}).get('value')=='monster' for x in comps['minecraft:behavior.nearest_attackable_target']['entity_types']), name

def test_natural_gravebound_hostiles_keep_their_hostile_revenge_ai():
    for name in HOSTILE:
        ent=load_entity(name)
        comps=ent['components']
        assert 'minecraft:behavior.hurt_by_target' in comps, name
        assert 'minecraft:tameable' in comps, name
        assert 'minecraft:behavior.hurt_by_target' in comps, name
        assert 'gravebound:boss_bound_minion' in ent['component_groups'], name
        filtered=ent['component_groups']['gravebound:boss_bound_minion']['minecraft:behavior.hurt_by_target']
        assert filtered['entity_types'][0]['filters']['value']=='monster' and filtered['hurt_owner'] is False, name

def test_follow_command_uses_native_owner_pathfinding_without_impulse_competition():
    js=(BP/'scripts'/'main.js').read_text(encoding='utf-8')
    assert 'syncOwnedUnitFollowBehavior(e,player,command)' in js
    assert 'tameable.tame(player)' in js
    assert 'gravebound:enable_follow_owner' in js and 'gravebound:disable_follow_owner' in js
    assert 'function updateOwnedFollowMovement()' in js
    assert 'system.runInterval(updateOwnedFollowMovement,5)' in js
    assert 'findLegionNavigationPoint(entity.dimension,player.location.x,player.location.z,player.location.y,entity)' in js
    assert 'const velocity=entity.getVelocity();' in js
    assert 'const nearbyHostiles=hostileNear(entity,10);' in js
    assert 'if(isUnitActivelyEngaged(entity,now,nearbyHostiles))continue' in js
    assert 'if(hostileNear(entity,10).length>0)continue' not in js
    assert 'if(d>64&&legionNavigationNeedsRecovery(e,now))' in js

def test_summon_spawns_use_safe_spaced_navigation_points():
    js=(BP/'scripts'/'main.js').read_text(encoding='utf-8')
    assert 'function findLegionSpawnPosition(player,id)' in js
    assert 'const pos=findLegionSpawnPosition(player,id);' in js
    assert 'pos=findLegionSpawnPosition(target,id);' in js
    assert 'player.location.x+2.5' not in js
    assert 'player.location.z+1.5' not in js
    assert 'Math.max(2.7,playerClearance+0.1)' in js
    assert 'Math.max(3.5,playerClearance+0.55)' in js
    assert 'const rings=[2.7,3.2,3.8,4.4]' not in js


def test_spawn_geometry_uses_stable_block_air_api_not_prerelease_is_solid():
    js=(BP/'scripts'/'main.js').read_text(encoding='utf-8')
    assert 'block.isAir===true' in js
    assert 'block.isAir===false' in js
    assert '.isSolid' not in js[js.index('const LEGION_BODY_HEIGHT='):js.index('function legionRayBlocked')]
