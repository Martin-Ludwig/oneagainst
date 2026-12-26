// The act at the hill whose view was lost. HOUSE picks a part, several of them can run at once:
// land (the arrival), map, run (the way up), boss, home (what is told afterwards), after (the map in the end and the bed).
// HITS, PACE and EVERY say how long it plays, how fast and how often it looks, KEYS which skills it uses in turn.
// ROAD=hard takes the back stairs, NIGHT=1 or 2 one of the nights, PAD=1 plays with the keyboard.
const before = ['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn', 'shadow', 'illusion', 'mesmer', 'hush', 'forest', 'earth', 'frost', 'storm', 'bath', 'square', 'alley', 'office', 'ring', 'parcel', 'mail', 'freight', 'drawer', 'doors', 'noses', 'july', 'thaw', 'kitchen', 'crystal', 'shore', 'paint', 'skies', 'picnic', 'fair', 'jokes'];
const seen = ['prologue/2', 'visit', 'shadow', 'magpie', 'ending', 'mask', 'duo', 'dusk', 'parked', 'evening_lake', 'mayor', 'six', 'aria', 'tucked', 'steps', 'bunks', 'lullaby', 'bowls', 'low', 'bench', 'deep', 'chairs', 'bath', 'tide', 'dock', 'fist', 'nudge', 'whom', 'room', 'quarrel', 'promise', 'case', 'rollout', 'tipped', 'sandwich', 'suitcases', 'grey', 'thirteen', 'ring', 'verdict',
  'depot', 'ribbon', 'listening', 'barrel', 'search', 'letter', 'emil', 'owed', 'homeward', 'table', 'feast', 'august', 'fork', 'doorsteps', 'carrots', 'beach', 'doormat', 'towels', 'parlour', 'stamp1', 'stamp2', 'stamp3', 'glass', 'board', 'wet', 'nosenight', 'rounds',
  'bay', 'oven', 'echo', 'oven_home', 'echo_home', 'matching', 'ironing', 'wall', 'drips', 'saidno', 'twoskies', 'hill', 'hill_home', 'guffaw', 'penguin', 'penguin_home', 'new_laugh'];

module.exports = async ({shot, tap, wait, save, page}) => {
  const part = process.env.HOUSE || 'map', EVERY = +process.env.EVERY || 2;
  const inside = part !== 'land', beaten = part === 'home' || part === 'after' || process.env.NIGHT;
  let n = 0;
  const see = () => shot(`house-${part}${process.env.ROAD || ''}${process.env.NIGHT || ''}${process.env.PAD ? 'pad' : ''}-${String(n++).padStart(2, '0')}`);
  const go = async (x, y, ms = 900) => { if (x + y) await tap(x, y); await wait(ms); await see(); };
  const story = async (times, x = 320, y = 200) => { for (let i = 0; i < times; i++) { await wait(1300); await see(); await tap(x, y); } };
  await save({
    rank: 40, gold: 12500, supplies: 90, scrap: +process.env.SCRAP || 30, crumbs: 41, met: [], heard: ['tides', 'starcrumbs', 'moods'],
    skills: ['basic_jab', 'basic_blade', 'basic_heavy', 'basic_guard', 'basic_kick', 'storm_rain', 'earth_maul', 'frost_snowball', 'forest_vine', 'neon_uppercut'],
    levels: Object.fromEntries((process.env.LEVELS || '').split(',').filter(Boolean).map(k => [k, 3])), tiers: JSON.parse(process.env.TIERS || '{}'),
    nights: {house: (+process.env.NIGHT || 3) - 1}, host: {cups: +process.env.CUPS || 0},
    seen: [...seen, ...(inside ? ['view'] : []), ...(part === 'after' ? ['view_home'] : []), ...(process.env.SEEN || '').split(',').filter(Boolean)],
    told: ['nets', 'dinner', 'ferry', 'lamp', 'shade', 'blanket', 'numbers', 'refund', 'awake', 'boxes', 'nose', 'footprints', 'towel', 'ripples', 'fence', 'halfhill', 'pies', ...(part === 'after' ? ['cups'] : [])],
    challenges: [...before, ...(beaten ? ['house'] : [])].map(i => i + '/boss'), finished: ['rounds', 'bay', 'guffaw'],
  });
  await see();
  await go(460, 324);
  if (process.env.TAPS) { for (const t of JSON.parse(process.env.TAPS)) await go(...t); return; }
  if (part === 'land') { await go(546, 436, 1500); await go(546, 436); await go(224, 300); await go(546, 436); await story(+process.env.LINES || 10); await see(); return; }
  if (part === 'map' || part === 'home' || part === 'after') { await go(224, 300); await go(158, 316); return; }
  await go(224, 300);
  await go(546, 436, 1200);
  await go(530, 430, 1600);
  const down = process.env.PAD ? i => page.keyboard.press(['1', '2', '3', '4'][i]) : i => tap([70, 207, 433, 570][i], 400);
  const order = process.env.KEYS || '020103';
  for (let i = 0; i < (+process.env.HITS || 60); i++) {
    if (i % 6 === 0) await tap(process.env.ROAD === 'hard' ? 480 : 160, 250);
    await down(+order[i % order.length]);
    await wait(+process.env.PACE || 300);
    if (i % EVERY === 0) await see();
  }
  if (process.env.AFTER) { await wait(1500); await see(); await tap(320, 436); await story(+process.env.AFTER, 555, 425); }
};
