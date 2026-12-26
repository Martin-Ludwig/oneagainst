// The first act of the third saga. PART picks a part, several of them can run at once:
// land (the arrival), map, hedge, hall, gate (each with everything before it done), after (the map in the end).
// TAPS is the way there as [[x, y, ms], ...]. HITS, PACE and EVERY say how long it plays, how fast and how often it looks, KEYS which skills it uses in turn.
// LATER is what it does afterwards, like TAPS. NIGHT=1 to 3 is one of the nights, ROAD=hard takes the other road, PAD=1 plays with the keyboard.
const {before, seen} = require('./yesterday.js');
const areas = ['plot', 'hedge', 'hall', 'gate'], tales = ['tidy_garden', 'ring_once', 'somebody_wins'];

module.exports = async ({shot, tap, wait, save, page}) => {
  const part = process.env.PART || 'map', EVERY = +process.env.EVERY || 2, night = +process.env.NIGHT || 3;
  const done = {hedge: 1, hall: 2, gate: 3, after: 4}[part] || 0;
  let n = 0;
  const see = () => shot(`even-${part}${process.env.ROAD || ''}${process.env.NIGHT || ''}${process.env.PAD ? 'pad' : ''}${process.env.TAG || ''}-${String(n++).padStart(2, '0')}`);
  const go = async (x, y, ms = 900) => { if (typeof x === 'string') { await page.keyboard.press(x); ms = y; } else if (x + y) await tap(x, y); await wait(ms); await see(); };
  await save({
    rank: 40, gold: 12500, supplies: 90, scrap: 30, crumbs: 41, met: [], heard: ['tides', 'starcrumbs', 'moods', 'floors', 'twice', 'pull'],
    skills: ['basic_jab', 'basic_blade', 'basic_heavy', 'basic_guard', 'basic_kick', 'plot_fork', 'plot_tea', 'plot_turnip', 'plot_beans', 'plot_robe', 'hedge_shears', 'hedge_sugar', 'hedge_sweater', 'hedge_trim', 'hedge_fence', 'hall_mallet', 'hall_air', 'hall_counter', 'hall_point', 'hall_hands'],
    loadout: JSON.parse(process.env.LOADOUT || '["plot_fork","plot_tea","plot_turnip","plot_beans"]'),
    nights: Object.fromEntries(areas.map(a => [a, night - 1])), trips: process.env.AGAIN ? {plot: 1, hedge: 1, hall: 1} : {}, host: {tidy_garden: 20, ring_once: 60, somebody_wins: 20},
    seen: [...seen, 'yesterday', 'five_to_six', 'at_six', 'spare_bowl', 'found_her', 'shelf_home', 'another_morning', ...(part !== 'land' ? ['evenfield'] : []), ...['one_name', 'both_papers', 'the_day_before'].slice(0, process.env.VISITS ? done - 1 : done), ...(done > 3 ? ['second_gate', 'first_row'] : []), ...(process.env.SEEN || '').split(',').filter(Boolean)],
    told: ['nets', 'dinner', 'ferry', 'lamp', 'shade', 'blanket', 'numbers', 'refund', 'awake', 'boxes', 'nose', 'footprints', 'towel', 'ripples', 'fence', 'halfhill', 'pies', 'cups', 'flying', 'door', 'supper_ready', 'august_hat', 'free_chair', ...tales.slice(0, process.env.TALE ? done - 1 : done)],
    challenges: [...before, 'lane', 'noon', 'supper', 'closing', 'shelf', ...areas.slice(0, done)].map(i => i + '/boss'), finished: ['rounds', 'bay', 'guffaw', 'postoffice', 'yesterday'],
  });
  await see();
  for (const t of JSON.parse(process.env.TAPS || '[]')) await go(...t);
  if (!process.env.HITS) return;
  const down = process.env.PAD ? i => page.keyboard.press(['1', '2', '3', '4'][i]) : i => tap([70, 207, 433, 570][i], 400); // also on the buttons of a scene
  const order = process.env.KEYS || '020103';
  for (let i = 0; i < +process.env.HITS; i++) {
    if (i % 6 === 0) await tap(process.env.ROAD === 'hard' ? 480 : 160, 250);
    await down(+order[i % order.length]);
    await wait(+process.env.PACE || 300);
    if (i % EVERY === 0) await see();
  }
  for (const t of JSON.parse(process.env.LATER || '[]')) await go(...t);
};
