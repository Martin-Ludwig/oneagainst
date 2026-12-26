// The act at the post office. POST picks a part, several of them can run at once:
// land (the arrival), map, wait (the second area is open), home (the ending), after (the map in the end).
// TAPS is the way there as [[x, y, ms], ...]. HITS, PACE and EVERY say how long it plays, how fast and how often it looks, KEYS which skills it uses in turn.
// ROAD=hard takes the other road, NIGHT=1 to 4 one of the nights, PAD=1 plays with the keyboard.
const before = ['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn', 'shadow', 'illusion', 'mesmer', 'hush', 'forest', 'earth', 'frost', 'storm', 'bath', 'square', 'alley', 'office', 'ring', 'parcel', 'mail', 'freight', 'drawer', 'doors', 'noses', 'july', 'thaw', 'kitchen', 'crystal', 'shore', 'paint', 'skies', 'picnic', 'fair', 'jokes', 'house'];
const seen = ['prologue/2', 'visit', 'shadow', 'magpie', 'ending', 'mask', 'duo', 'dusk', 'parked', 'evening_lake', 'mayor', 'six', 'aria', 'tucked', 'steps', 'bunks', 'lullaby', 'bowls', 'low', 'bench', 'deep', 'chairs', 'bath', 'tide', 'dock', 'fist', 'nudge', 'whom', 'room', 'quarrel', 'promise', 'case', 'rollout', 'tipped', 'sandwich', 'suitcases', 'grey', 'thirteen', 'ring', 'verdict',
  'depot', 'ribbon', 'listening', 'barrel', 'search', 'letter', 'emil', 'owed', 'homeward', 'table', 'feast', 'august', 'fork', 'doorsteps', 'carrots', 'beach', 'doormat', 'towels', 'parlour', 'stamp1', 'stamp2', 'stamp3', 'glass', 'board', 'wet', 'nosenight', 'rounds',
  'bay', 'oven', 'echo', 'oven_home', 'echo_home', 'matching', 'ironing', 'wall', 'drips', 'saidno', 'twoskies', 'hill', 'hill_home', 'guffaw', 'penguin', 'penguin_home', 'new_laugh', 'view', 'view_home', 'cups', 'bedside'];

module.exports = async ({shot, tap, wait, save, page}) => {
  const part = process.env.POST || 'map', EVERY = +process.env.EVERY || 2;
  const inside = part !== 'land', second = ['wait', 'string', 'home', 'after'].includes(part), over = part === 'home' || part === 'after' || process.env.NIGHT;
  let n = 0;
  const see = () => shot(`post-${part}${process.env.ROAD || ''}${process.env.NIGHT || ''}${process.env.PAD ? 'pad' : ''}-${String(n++).padStart(2, '0')}`);
  const go = async (x, y, ms = 900) => { if (x + y) await tap(x, y); await wait(ms); await see(); };
  await save({
    rank: 40, gold: 12500, supplies: 90, scrap: 30, crumbs: 41, met: [], heard: ['tides', 'starcrumbs', 'moods', 'floors'],
    skills: ['basic_jab', 'basic_blade', 'basic_heavy', 'basic_guard', 'basic_kick', 'post_cut', 'post_wax', 'post_cart', 'post_horn', 'post_air', 'waiting_knot', 'waiting_line'],
    loadout: JSON.parse(process.env.LOADOUT || '["post_cut","post_horn","post_cart","post_air"]'),
    nights: {post: (+process.env.NIGHT || 3) - 1, waiting: (+process.env.NIGHT || 3) - 1}, host: {flying: 20, door: over ? 20 : 3},
    seen: [...seen, ...(inside ? ['postoffice'] : []), ...(second ? ['waiting_room', 'five'] : []), ...(part === 'after' ? ['for_everybody'] : []), ...(process.env.SEEN || '').split(',').filter(Boolean)],
    told: ['nets', 'dinner', 'ferry', 'lamp', 'shade', 'blanket', 'numbers', 'refund', 'awake', 'boxes', 'nose', 'footprints', 'towel', 'ripples', 'fence', 'halfhill', 'pies', 'cups', ...(second ? ['flying'] : []), ...(part === 'after' ? ['door'] : [])],
    challenges: [...before, ...(second ? ['post'] : []), ...(over ? ['waiting'] : [])].map(i => i + '/boss'), finished: ['rounds', 'bay', 'guffaw'],
  });
  await see();
  for (const t of JSON.parse(process.env.TAPS || '[]')) await go(...t);
  if (!process.env.HITS) return;
  const down = process.env.PAD ? i => page.keyboard.press(['1', '2', '3', '4'][i]) : i => tap([70, 207, 433, 570][i], 400);
  const order = process.env.KEYS || '020103';
  for (let i = 0; i < +process.env.HITS; i++) {
    if (i % 6 === 0) await tap(process.env.ROAD === 'hard' ? 480 : 160, 250);
    await down(+order[i % order.length]);
    await wait(+process.env.PACE || 300);
    if (i % EVERY === 0) await see();
  }
};
