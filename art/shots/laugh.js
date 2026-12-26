// The act that nobody finds funny. LAUGH picks a part, several of them can run at once:
// land (the way there), map, fair and jokes (briefing and a run), home (what is told afterwards), booth.
// HITS, PACE and EVERY say how long it plays, how fast and how often it looks, AFTER how many pictures follow the fight.
// TAPS are places to tap with the time until the picture, 0, 0 only waits.
// ROAD=hard takes the second road, NIGHT=1 or 2 one of the nights, KEYS=1 plays with the keys of the handheld.
const before = ['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn', 'shadow', 'illusion', 'mesmer', 'hush', 'forest', 'earth', 'frost', 'storm', 'bath', 'square', 'alley', 'office', 'ring', 'parcel', 'mail', 'freight', 'drawer', 'doors', 'noses', 'july', 'thaw', 'kitchen', 'crystal', 'shore', 'paint', 'skies', 'picnic'];
const seen = ['prologue/2', 'visit', 'shadow', 'magpie', 'ending', 'mask', 'duo', 'dusk', 'parked', 'evening_lake', 'mayor', 'six', 'aria', 'tucked', 'steps', 'bunks', 'lullaby', 'bowls', 'low', 'bench', 'deep', 'chairs', 'bath', 'tide', 'dock', 'fist', 'nudge', 'whom', 'room', 'quarrel', 'promise', 'case', 'rollout', 'tipped', 'sandwich', 'suitcases', 'grey', 'thirteen', 'ring', 'verdict',
  'depot', 'ribbon', 'listening', 'barrel', 'search', 'letter', 'emil', 'owed', 'homeward', 'table', 'feast', 'august', 'fork', 'doorsteps', 'carrots', 'beach', 'doormat', 'towels', 'parlour', 'stamp1', 'stamp2', 'stamp3', 'glass', 'board', 'wet', 'nosenight', 'rounds'];

module.exports = async ({shot, tap, wait, save, page}) => {
  const part = process.env.LAUGH || 'map', jokes = ['jokes', 'home'].includes(part);
  const EVERY = +process.env.EVERY || 2;
  let n = 0;
  const see = () => shot(`laugh-${part}${process.env.ROAD || ''}${process.env.NIGHT || ''}-${String(n++).padStart(2, '0')}`);
  const go = async (x, y, ms = 900) => { if (x + y) await tap(x, y); await wait(ms); await see(); };
  const story = async (times, x = 320, y = 200) => { for (let i = 0; i < times; i++) { await wait(1300); await see(); await tap(x, y); } };
  const done = [...(jokes || process.env.NIGHT ? ['fair'] : []), ...(part === 'home' || process.env.NIGHT ? ['jokes'] : [])];
  await save({
    rank: 40, gold: 12500, supplies: 90, scrap: 30, crumbs: 41, met: [], heard: ['tides', 'starcrumbs', 'moods'],
    skills: ['basic_jab', 'basic_blade', 'basic_heavy', 'basic_guard', 'basic_kick', 'storm_rain', 'earth_maul', 'frost_snowball', 'forest_vine', 'neon_uppercut'],
    levels: Object.fromEntries((process.env.LEVELS || '').split(',').filter(Boolean).map(k => [k, 3])), tiers: JSON.parse(process.env.TIERS || '{}'),
    nights: {fair: (+process.env.NIGHT || 3) - 1, jokes: (+process.env.NIGHT || 3) - 1},
    seen: [...seen, 'bay', 'oven', 'echo', 'oven_home', 'echo_home', 'matching', 'ironing', 'wall', 'drips', 'saidno', 'twoskies', 'hill', 'hill_home', ...(part === 'land' ? [] : ['guffaw']), ...(process.env.SEEN || '').split(',').filter(Boolean)],
    told: ['nets', 'dinner', 'ferry', 'lamp', 'shade', 'blanket', 'numbers', 'refund', 'awake', 'boxes', 'nose', 'footprints', 'towel', 'ripples', 'fence', ...(process.env.TOLD || 'halfhill').split(','), ...(jokes || process.env.NIGHT ? ['pies'] : [])],
    challenges: [...before, ...done].map(i => i + '/boss'), finished: ['rounds', 'bay'],
  });
  await see();
  if (part === 'home') { await go(62, 424); await go(82, 36); await go(460, 324); return; }
  await go(460, 324);
  if (part === 'land') { await go(546, 436); await go(546, 436); await story(+process.env.LINES || 12); await see(); return; }
  if (part === 'map') { await go(188, 172); await go(488, 176); await go(162, 234); await go(320, 380); await go(300, 190); await go(236, 292); await go(236, 292); await go(320, 380); return; }
  await go(...(part === 'jokes' ? [488, 176] : [188, 172]));
  await go(546, 436, 1200);
  await go(530, 430, 1600);
  await story(+process.env.WORDS || 1);
  if (process.env.SKIP) await go(598, 36, 600);
  for (let i = 0; i < (+process.env.HITS || 60); i++) { if (process.env.ROAD) { await tap(process.env.ROAD === 'hard' ? 480 : 160, 250); if (process.env.WORDS) await tap(598, 36); } await tap([70, 207, 433, 570][(process.env.KEYS || '020103').at(i % (process.env.KEYS || '020103').length)], 400); await wait(+process.env.PACE || 300); if (i % EVERY === 0) await see(); }
  if (process.env.AFTER) { await wait(1500); await see(); await tap(320, 436); await story(+process.env.AFTER, 555, 425); }
};
