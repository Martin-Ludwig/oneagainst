// The short act between two sagas. PART picks a part, several of them can run at once:
// land (the arrival), map (before the way there), found (she is on board again), after (the morning on the shore was told).
// TAPS is the way there as [[x, y, ms], ...]. HITS, PACE and EVERY say how long it plays, how fast and how often it looks, KEYS which skills it uses in turn.
// LATER is what it does afterwards, like TAPS. NIGHT=1 to 3 is one of the nights, PAD=1 plays with the keyboard.
const {before, seen} = require('./yesterday.js');

module.exports = async ({shot, tap, wait, save, page}) => {
  const part = process.env.PART || 'map', EVERY = +process.env.EVERY || 2, night = +process.env.NIGHT || 3;
  const far = {map: 1, found: 2, after: 3}[part] || 0;
  let n = 0;
  const see = () => shot(`shelf-${part}${process.env.NIGHT || ''}${process.env.PAD ? 'pad' : ''}${process.env.TAG || ''}-${String(n++).padStart(2, '0')}`);
  const go = async (x, y, ms = 900) => { if (typeof x === 'string') { await page.keyboard.press(x); ms = y; } else if (x + y) await tap(x, y); await wait(ms); await see(); };
  await save({
    rank: 40, gold: 12500, supplies: 90, scrap: 30, crumbs: 41, met: [], heard: ['tides', 'starcrumbs', 'moods', 'floors', 'twice'],
    skills: ['basic_jab', 'basic_blade', 'basic_heavy', 'basic_guard', 'basic_kick', 'shelf_clam', 'shelf_broth', 'shelf_nap', 'shelf_anchor', 'shelf_tight', ...(far > 2 ? ['shelf_plate'] : [])],
    loadout: JSON.parse(process.env.LOADOUT || '["shelf_clam","shelf_tight","shelf_anchor","shelf_broth"]'),
    nights: {shelf: night - 1}, trips: process.env.AGAIN ? {shelf: 1} : {}, host: {supper_ready: 20, august_hat: 60, free_chair: 20},
    seen: [...seen, 'yesterday', 'five_to_six', 'at_six', ...['spare_bowl', 'found_her', 'shelf_home'].slice(0, far), ...(process.env.SEEN || '').split(',').filter(Boolean)],
    told: ['nets', 'dinner', 'ferry', 'lamp', 'shade', 'blanket', 'numbers', 'refund', 'awake', 'boxes', 'nose', 'footprints', 'towel', 'ripples', 'fence', 'halfhill', 'pies', 'cups', 'flying', 'door', 'supper_ready', 'august_hat', 'free_chair'],
    challenges: [...before, 'lane', 'noon', 'supper', 'closing', ...(far > 2 ? ['shelf'] : [])].map(i => i + '/boss'), finished: ['rounds', 'bay', 'guffaw', 'postoffice', 'yesterday'],
  });
  await see();
  for (const t of JSON.parse(process.env.TAPS || '[]')) await go(...t);
  if (!process.env.HITS) return;
  const down = process.env.PAD ? i => page.keyboard.press(['1', '2', '3', '4'][i]) : i => tap([70, 207, 433, 570][i], 400); // also on the buttons of a scene
  const order = process.env.KEYS || '010203';
  for (let i = 0; i < +process.env.HITS; i++) {
    if (i % 6 === 0) await tap(160, 250);
    await down(+order[i % order.length]);
    await wait(+process.env.PACE || 300);
    if (i % EVERY === 0) await see();
  }
  for (const t of JSON.parse(process.env.LATER || '[]')) await go(...t);
};
