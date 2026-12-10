'use strict';
const fs = require('node:fs');
const vm = require('node:vm');
const source = fs.readFileSync('src/BP/scripts/main.js', 'utf8');
const start = source.indexOf('function chooseTacticalTarget(');
const end = source.indexOf('function doctrineSafeNudge(', start);
if (start < 0 || end < 0) throw new Error('Could not isolate tactical target selector');

const context = {
  world: { getAbsoluteTime: () => 100 },
  distance: (a, b) => Math.hypot(a.x - b.x, a.z - b.z),
  hostileFocusPriority: (_owner, target) => Number(target.priority || 0),
  unitHasLearnedTrait: (entity, trait) => {
    try { return JSON.parse(entity.getDynamicProperty('gravebound:unit_traits') || '[]').includes(trait); }
    catch { return false; }
  },
  alliesNear: () => [],
  legionHealthRatio: target => Number(target.hp ?? 1),
  doctrineIsBoss: target => target.boss === true,
  unitTraitTargetBias: () => 0,
  doctrinePersonality: id => id ? { stickiness: 0 } : null,
  legendaryTemperament: () => null,
  doctrineTargetScore: (_entity, target, doctrine) => {
    const d = Math.hypot(target.location.x, target.location.z);
    const hp = Number(target.hp ?? 1);
    const boss = target.boss === true;
    if (doctrine === 'ravager') return hp * 62 + d * 0.52 - (boss ? 5 : 0) + (hp > 0.58 ? 8 : 0);
    return d;
  }
};
vm.runInNewContext(source.slice(start, end) + '\nthis.chooseTacticalTarget = chooseTacticalTarget;', context);

function makeEntity(properties = {}) {
  const data = {
    'gravebound:owner': 'owner-1',
    'gravebound:rank': 3,
    'gravebound:squad_doctrine': 'balanced',
    ...properties
  };
  return {
    location: { x: 0, y: 0, z: 0 },
    getDynamicProperty: key => data[key],
    setDynamicProperty: (key, value) => { data[key] = value; }
  };
}
function foe(id, x, z, hp = 1, extras = {}) {
  return { id, location: { x, y: 0, z }, hp, ...extras };
}
function assert(condition, message) {
  if (!condition) throw new Error(message);
}
const select = context.chooseTacticalTarget;
let passed = 0;

// Aggressive and Pursuit must place a boss ahead of an ordinary target when other values tie.
{
  const entity = makeEntity({ 'gravebound:squad_doctrine': 'aggressive' });
  const ordinary = foe('ordinary', 5, 0);
  const boss = foe('boss', 5, 0, 1, { boss: true });
  assert(select(entity, [ordinary, boss], 'vanguard', 1) === boss, 'Aggressive doctrine failed to prioritize a boss');
  passed++;
}
{
  const entity = makeEntity({ 'gravebound:squad_doctrine': 'pursuit' });
  const ordinary = foe('ordinary', 5, 0);
  const boss = foe('boss', 5, 0, 1, { boss: true });
  assert(select(entity, [ordinary, boss], 'vanguard', 1) === boss, 'Pursuit doctrine failed to prioritize a boss');
  passed++;
}

// Vengeful instinct must beat non-player shared/adaptive reports, while a manual mark beats Vengeful.
{
  const entity = makeEntity({
    'gravebound:unit_traits': '["vengeful"]',
    'gravebound:unit_last_attacker': 'attacker',
    'gravebound:unit_last_attacker_until': 500
  });
  const attacker = foe('attacker', 10, 0);
  const shared = foe('shared', 2, 0);
  const adaptive = foe('adaptive', 1, 0);
  assert(select(entity, [shared, adaptive, attacker], 'vanguard', 3, shared, adaptive, shared) === attacker, 'Vengeful instinct was overridden by squad or General intelligence');
  passed++;
  const marked = foe('marked', 14, 0, 1, { priority: 2 });
  assert(select(entity, [attacker, shared, marked], 'vanguard', 3, shared, undefined, shared) === marked, 'Manual player mark did not retain top priority');
  passed++;
}

// Shared intel should influence, not erase, the individual doctrine's target scoring.
{
  const entity = makeEntity({ 'gravebound:ascension_path': 'ravager' });
  const weakened = foe('weakened', 10, 0, 0.2);
  const shared = foe('shared', 5, 0, 1);
  assert(select(entity, [shared, weakened], 'vanguard', 3, shared, undefined) === weakened, 'Shared intel overrode the Ravager doctrine’s stronger execution opportunity');
  passed++;
}

// A still-valid current target is retained when a challenger is only marginally better.
{
  const current = foe('current', 5, 0, 0.5);
  const challenger = foe('challenger', 5, 0, 0.4);
  const entity = makeEntity({
    'gravebound:ascension_path': 'ravager',
    'gravebound:brain_target': 'current',
    'gravebound:brain_target_lock_until': 1000
  });
  assert(select(entity, [challenger, current], 'vanguard', 3) === current, 'Champion/Legendary target commitment failed to retain a viable target');
  passed++;
}


// A General's call should bias only its own cohort and must not erase role judgement.
{
  const entity = makeEntity({ 'gravebound:ascension_path': '' });
  const nearby = foe('nearby', 4, 0);
  const generalCall = foe('general-call', 6, 0);
  assert(select(entity, [nearby, generalCall], 'vanguard', 3, undefined, undefined, generalCall) === generalCall, "General squad-local call did not influence target selection");
  passed++;
}
{
  const entity = makeEntity({ 'gravebound:ascension_path': 'ravager' });
  const weakened = foe('weakened', 10, 0, 0.2);
  const generalCall = foe('general-call', 4, 0, 1);
  assert(select(entity, [generalCall, weakened], 'vanguard', 3, undefined, undefined, generalCall) === weakened, 'General call overrode the Ravager execution doctrine');
  passed++;
}

console.log(`${passed}/8 tactical targeting simulation tests passed`);
