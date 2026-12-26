// The first world of the second saga. AUGUST picks a part, several of them can run at once:
// land (the flight there), doors, noses, july (briefing and a fight), end (the last fight and what comes after it), home (ship and map).
const before = ['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn', 'shadow', 'illusion', 'mesmer', 'hush', 'forest', 'earth', 'frost', 'storm', 'bath', 'square', 'alley', 'office', 'ring', 'parcel', 'mail', 'freight', 'drawer'];
const seen = ['prologue/2', 'visit', 'shadow', 'magpie', 'ending', 'mask', 'duo', 'dusk', 'parked', 'evening_lake', 'mayor', 'six', 'aria', 'tucked', 'steps', 'bunks', 'lullaby', 'bowls', 'low', 'bench', 'deep', 'chairs', 'bath', 'tide', 'dock', 'fist', 'nudge', 'whom', 'room', 'quarrel', 'promise', 'case', 'rollout', 'tipped', 'sandwich', 'suitcases', 'grey', 'thirteen', 'ring', 'verdict',
  'depot', 'ribbon', 'listening', 'barrel', 'search', 'letter', 'emil', 'owed', 'homeward', 'table', 'feast'];
const places = {doors: [196, 164], noses: [368, 200], july: [544, 224], end: [392, 316]};
const steps = {land: 0, doors: 0, noses: 1, july: 2, end: 3, home: 1};
const ids = ['doors', 'noses', 'july'], visits = ['doormat', 'towels', 'parlour'];

module.exports = async ({shot, tap, wait, save, page}) => {
  const part = process.env.AUGUST || 'doors', done = steps[part];
  let n = 0;
  const see = () => shot(`august-${part}-${String(n++).padStart(2, '0')}`);
  const story = async (times, at = [320, 200]) => { for (let i = 0; i < times; i++) { await wait(1300); await see(); await tap(...at); } };
  await save({
    rank: 40, gold: 2500, supplies: 90, scrap: 30, host: {}, met: [], heard: ['tides'],
    skills: ['basic_jab', 'basic_blade', 'basic_heavy', 'basic_guard', 'basic_kick', 'storm_rain', 'earth_maul', 'frost_snowball', 'forest_vine', 'neon_uppercut'],
    seen: [...seen, ...(part === 'land' ? [] : ['august', 'fork', ...visits.slice(0, done)])],
    told: ['nets', 'dinner', 'ferry', 'lamp', 'shade', 'blanket', 'numbers', 'refund', 'awake', 'boxes', ...['nose', 'footprints', 'towel'].slice(0, done)],
    challenges: [...before, ...ids.slice(0, done)].map(i => i + '/boss'),
  });
  await see();
  if (part === 'home') { await tap(62, 424); await wait(900); await see(); await tap(110, 262); await wait(300); await see(); return; }
  await tap(460, 324); await wait(900); await see();
  if (part === 'land') {
    await tap(546, 436); await wait(900); await see(); await tap(546, 436); await story(4); await tap(320, 436); await story(9);
    return;
  }
  await tap(...places[part]); await wait(700); await see();
  await tap(546, 436); await wait(1200); await see();
  await tap(530, 430); await wait(1600); await see();
  await story(+process.env.LINES || 0);
  for (let i = 0; i < (+process.env.TAPS || 70); i++) { await tap([70, 207, 433, 570][[0, 2, 0, 1, 0, 3][i % 6]], 400); await wait(300); if (i % 2) await see(); }
};
