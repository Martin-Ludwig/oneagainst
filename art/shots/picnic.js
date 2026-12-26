// The act that leads back to The Rounds. PICNIC picks a part, several of them can run at once:
// land (the way there), map, road (briefing and a run), home (what is told afterwards), smith and ants.
// HITS, PACE and EVERY say how long it plays, how fast and how often it looks, AFTER how many pictures follow the fight.
// TAPS are places to tap with the time until the picture, 0, 0 only waits.
// ROAD=hard takes the taller grass, NIGHT=1 or 2 one of the nights, KEYS=1 plays with the keys of the handheld.
const before = ['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn', 'shadow', 'illusion', 'mesmer', 'hush', 'forest', 'earth', 'frost', 'storm', 'bath', 'square', 'alley', 'office', 'ring', 'parcel', 'mail', 'freight', 'drawer', 'doors', 'noses', 'july', 'thaw', 'kitchen', 'crystal', 'shore', 'paint', 'skies'];
const seen = ['prologue/2', 'visit', 'shadow', 'magpie', 'ending', 'mask', 'duo', 'dusk', 'parked', 'evening_lake', 'mayor', 'six', 'aria', 'tucked', 'steps', 'bunks', 'lullaby', 'bowls', 'low', 'bench', 'deep', 'chairs', 'bath', 'tide', 'dock', 'fist', 'nudge', 'whom', 'room', 'quarrel', 'promise', 'case', 'rollout', 'tipped', 'sandwich', 'suitcases', 'grey', 'thirteen', 'ring', 'verdict',
  'depot', 'ribbon', 'listening', 'barrel', 'search', 'letter', 'emil', 'owed', 'homeward', 'table', 'feast', 'august', 'fork', 'doorsteps', 'carrots', 'beach', 'doormat', 'towels', 'parlour', 'stamp1', 'stamp2', 'stamp3', 'glass', 'board', 'wet', 'nosenight', 'rounds'];

module.exports = async ({shot, tap, wait, save, page}) => {
  const part = process.env.PICNIC || 'map', done = part === 'smith' || part === 'ants' || part === 'home' || process.env.NIGHT;
  const EVERY = +process.env.EVERY || 2;
  let n = 0;
  const see = () => shot(`picnic-${part}${process.env.ROAD || ''}${process.env.NIGHT || ''}-${String(n++).padStart(2, '0')}`);
  const go = async (x, y, ms = 900) => { if (x + y) await tap(x, y); await wait(ms); await see(); };
  const key = async (...names) => { for (const k of names) { await page.keyboard.press(k); await wait(400); } await see(); };
  const story = async (times, x = 320, y = 200) => { for (let i = 0; i < times; i++) { await wait(1300); await see(); await tap(x, y); } };
  await save({
    rank: 40, gold: 12500, supplies: 90, scrap: 30, crumbs: 41, met: [], heard: ['tides', ...(done && part !== 'home' ? ['starcrumbs'] : [])],
    skills: ['basic_jab', 'basic_blade', 'basic_heavy', 'basic_guard', 'basic_kick', 'storm_rain', 'earth_maul', 'frost_snowball', 'forest_vine', 'neon_uppercut'],
    levels: Object.fromEntries((process.env.LEVELS || '').split(',').filter(Boolean).map(k => [k, 3])), tiers: JSON.parse(process.env.TIERS || '{}'),
    nights: {picnic: (+process.env.NIGHT || 3) - 1},
    seen: [...seen, 'bay', 'oven', 'echo', 'oven_home', 'echo_home', 'matching', 'ironing', 'wall', 'drips', 'saidno', 'twoskies', ...(process.env.SEEN || '').split(',').filter(Boolean), ...(part === 'land' ? [] : ['hill']), ...(done && part !== 'home' ? ['hill_home'] : [])],
    told: ['nets', 'dinner', 'ferry', 'lamp', 'shade', 'blanket', 'numbers', 'refund', 'awake', 'boxes', 'nose', 'footprints', 'towel', 'ripples', 'fence'],
    challenges: [...before, ...(done ? ['picnic'] : [])].map(i => i + '/boss'), finished: ['rounds', 'bay'],
  });
  await see();
  if (part === 'home') { await tap(62, 424); await story(+process.env.LINES || 16, 320, 380); return; }
  if (part === 'smith') { await go(190, 424); await go(540, 200); }
  if (process.env.KEYS) { await key('ArrowDown'); await key('a'); }
  else if (part !== 'smith') await go(460, 324);
  if (part === 'land') { await go(546, 436); await go(546, 436); await story(+process.env.LINES || 14); await see(); return; }
  if (part === 'smith') { for (const [x, y, ms] of JSON.parse(process.env.TAPS || '[]')) await go(x, y, ms); return; }
  if (part === 'map') { await go(432, 116); await go(344, 100); return; }
  if (part === 'ants') { await wait(900); await go(340, 436); await go(320, 210); await go(320, 380); await go(320, 380); await go(36, 36); return; }
  await go(546, 436, 1200);
  await go(530, 430, 1600);
  await story(+process.env.WORDS || 0);
  for (let i = 0; i < (+process.env.HITS || 60); i++) { if (process.env.ROAD) await tap(process.env.ROAD === 'hard' ? 480 : 160, 250); await tap([70, 207, 433, 570][[0, 2, 0, 1, 0, 3][i % 6]], 400); await wait(+process.env.PACE || 300); if (i % EVERY === 1) await see(); }
  if (process.env.AFTER) { await wait(1500); await see(); await tap(320, 436); await story(+process.env.AFTER, 320, 380); }
};
