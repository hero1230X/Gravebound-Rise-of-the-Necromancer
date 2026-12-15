'use strict';
const fs = require('node:fs');
const vm = require('node:vm');
const source = fs.readFileSync('src/BP/scripts/main.js', 'utf8');
function assert(condition, message) { if (!condition) throw new Error(message); }
let passed = 0;

// The General's focus directive is written only to the squad passed to the broadcaster.
{
  const start = source.indexOf('function resolveGeneralSquadTarget(');
  const end = source.indexOf('function chooseTacticalTarget(', start);
  if (start < 0 || end < 0) throw new Error('Could not isolate squad directive helpers');
  const context = {};
  vm.runInNewContext(source.slice(start, end) + '\nthis.issueGeneralSquadDirective=issueGeneralSquadDirective; this.resolveGeneralSquadTarget=resolveGeneralSquadTarget;', context);
  function unit() { const props = {}; return { props, setDynamicProperty: (key, value) => { if (value === undefined) delete props[key]; else props[key] = value; }, getDynamicProperty: key => props[key] }; }
  const first = [unit(), unit()], other = [unit(), unit()], target = { id: 'target-1' };
  const issued = context.issueGeneralSquadDirective(first, target, 200, 150);
  assert(issued === 2, 'General directive was not issued to all loaded cohort members');
  assert(first.every(u => u.props['gravebound:general_focus_target'] === 'target-1'), 'Assigned cohort did not receive General focus');
  assert(other.every(u => !u.props['gravebound:general_focus_target']), 'General focus leaked into another cohort');
  assert(context.resolveGeneralSquadTarget(first[0], [target], 250) === target, 'Valid General focus was not resolved');
  assert(context.resolveGeneralSquadTarget(first[0], [target], 351) === undefined, 'Expired General focus remained active');
  passed++;
}

// Engagement geometry must put ranged roles behind the line, skirmishers on wider flanks,
// and support/artillery farther out than bulwarks during encirclement.
{
  const start = source.indexOf('function squadEngagementPosition(');
  const end = source.indexOf('function updateSquadRecovery(', start);
  if (start < 0 || end < 0) throw new Error('Could not isolate role-aware squad positioning');
  const context = {
    legionCombatRole: unit => unit.role,
    stableTacticalFlankSide: unit => Number(unit.side || 1)
  };
  vm.runInNewContext(source.slice(start, end) + '\nthis.squadEngagementPosition=squadEngagementPosition;', context);
  const target = { location: { x: 0, y: 0, z: 0 } }, anchor = { x: 0, y: 0, z: -12 };
  const pos = context.squadEngagementPosition;
  const vanguard = pos('advance', { role: 'vanguard' }, 0, 4, target, anchor, 0, 1);
  const artillery = pos('advance', { role: 'artillery' }, 1, 4, target, anchor, 0, 1);
  const dist = p => Math.hypot(p.x, p.z);
  assert(dist(artillery) > dist(vanguard) + 2, 'Advance did not reserve the rear line for artillery');
  const flankSkirmisher = pos('flank', { role: 'skirmisher', side: 1 }, 0, 4, target, anchor, 0, 2);
  const flankBulwark = pos('flank', { role: 'bulwark', side: 1 }, 1, 4, target, anchor, 0, 1);
  assert(dist(flankSkirmisher) > dist(flankBulwark) + 1.5, 'Flank manoeuvre did not send skirmishers wider');
  const encircleBulwark = pos('encircle', { role: 'bulwark' }, 0, 4, target, anchor, 0, 1);
  const encircleSupport = pos('encircle', { role: 'support' }, 1, 4, target, anchor, 0, 1);
  assert(dist(encircleSupport) > dist(encircleBulwark) + 3, 'Encirclement did not preserve a rear support ring');
  passed++;
}
console.log(`${passed}/2 squad coordination simulation tests passed`);
