// The act that ends the second saga. PART picks a part, several of them can run at once:
// land (the arrival), map, noon, supper, closing (each with everything before it done), after (the map in the end).
// TAPS is the way there as [[x, y, ms], ...]. HITS, PACE and EVERY say how long it plays, how fast and how often it looks, KEYS which skills it uses in turn.
// ROAD=hard takes the other road, NIGHT=1 to 3 one of the nights, PAD=1 plays with the keyboard, BELL=1 also taps where the last button is.
const before = ['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn', 'shadow', 'illusion', 'mesmer', 'hush', 'forest', 'earth', 'frost', 'storm', 'bath', 'square', 'alley', 'office', 'ring', 'parcel', 'mail', 'freight', 'drawer', 'doors', 'noses', 'july', 'thaw', 'kitchen', 'crystal', 'shore', 'paint', 'skies', 'picnic', 'fair', 'jokes', 'house', 'post', 'waiting'];
const seen = ['prologue/2', 'visit', 'shadow', 'magpie', 'ending', 'mask', 'duo', 'dusk', 'parked', 'evening_lake', 'mayor', 'six', 'aria', 'tucked', 'steps', 'bunks', 'lullaby', 'bowls', 'low', 'bench', 'deep', 'chairs', 'bath', 'tide', 'dock', 'fist', 'nudge', 'whom', 'room', 'quarrel', 'promise', 'case', 'rollout', 'tipped', 'sandwich', 'suitcases', 'grey', 'thirteen', 'ring', 'verdict',
  'depot', 'ribbon', 'listening', 'barrel', 'search', 'letter', 'emil', 'owed', 'homeward', 'table', 'feast', 'august', 'fork', 'doorsteps', 'carrots', 'beach', 'doormat', 'towels', 'parlour', 'stamp1', 'stamp2', 'stamp3', 'glass', 'board', 'wet', 'nosenight', 'rounds',
  'bay', 'oven', 'echo', 'oven_home', 'echo_home', 'matching', 'ironing', 'wall', 'drips', 'saidno', 'twoskies', 'hill', 'hill_home', 'guffaw', 'penguin', 'penguin_home', 'new_laugh', 'view', 'view_home', 'cups', 'bedside', 'postoffice', 'waiting_room', 'five', 'for_everybody'];
const areas = ['lane', 'noon', 'supper', 'closing'], tales = ['supper_ready', 'august_hat', 'free_chair'];

module.exports = async ({shot, tap, wait, save, page}) => {
  const part = process.env.PART || 'map', EVERY = +process.env.EVERY || 2;
  const done = {noon: 1, supper: 2, closing: 3, after: 4}[part] || 0, night = +process.env.NIGHT || 3;
  let n = 0;
  const see = () => shot(`yesterday-${part}${process.env.ROAD || ''}${process.env.NIGHT || ''}${process.env.PAD ? 'pad' : ''}-${String(n++).padStart(2, '0')}`);
  const go = async (x, y, ms = 900) => { if (x + y) await tap(x, y); await wait(ms); await see(); };
  await save({
    rank: 40, gold: 12500, supplies: 90, scrap: 30, crumbs: 41, met: [], heard: ['tides', 'starcrumbs', 'moods', 'floors', ...(process.env.TWICE ? ['twice'] : [])],
    skills: ['basic_jab', 'basic_blade', 'basic_heavy', 'basic_guard', 'basic_kick', 'lane_rope', 'lane_scrape', 'lane_kart', 'lane_catapult', 'noon_castle', 'noon_hat', 'supper_swan', 'supper_salt'],
    loadout: JSON.parse(process.env.LOADOUT || '["lane_rope","lane_scrape","lane_kart","lane_catapult"]'),
    nights: Object.fromEntries(areas.map(a => [a, night - 1])), trips: process.env.AGAIN ? {lane: 1, noon: 1, supper: 1, closing: 1} : {}, host: {supper_ready: 20, august_hat: 60, free_chair: 20},
    seen: [...seen, ...(part !== 'land' ? ['yesterday'] : []), ...(done > 3 ? ['five_to_six', 'at_six'] : []), ...(process.env.SEEN || '').split(',').filter(Boolean)],
    told: ['nets', 'dinner', 'ferry', 'lamp', 'shade', 'blanket', 'numbers', 'refund', 'awake', 'boxes', 'nose', 'footprints', 'towel', 'ripples', 'fence', 'halfhill', 'pies', 'cups', 'flying', 'door', ...tales.slice(0, done)],
    challenges: [...before, ...areas.slice(0, done)].map(i => i + '/boss'), finished: ['rounds', 'bay', 'guffaw', 'postoffice'],
  });
  await see();
  for (const t of JSON.parse(process.env.TAPS || '[]')) await go(...t);
  if (!process.env.HITS) return;
  const down = process.env.PAD ? i => page.keyboard.press(['1', '2', '3', '4'][i]) : i => tap([70, 207, 433, 570][i], 365); // above the last button
  const order = process.env.KEYS || '020103';
  for (let i = 0; i < +process.env.HITS; i++) {
    if (i % 6 === 0) await tap(process.env.ROAD === 'hard' ? 480 : 160, 250);
    if (process.env.BELL && i % 6 === 3) await tap(320, 430);
    await down(+order[i % order.length]);
    await wait(+process.env.PACE || 300);
    if (i % EVERY === 0) await see();
  }
};

Object.assign(module.exports, {before, seen}); // the way there is the same for the acts after it
