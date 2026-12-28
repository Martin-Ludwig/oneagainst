// The second act of the third saga. PART picks a part, several of them can run at once:
// land (the arrival), map (before), road (its area), after (the map in the end), boss (one step before the end of the way is not saved: play it with HITS).
// The other words are those of even.js.
const {before, seen} = require('./yesterday.js');
const fs = require('fs'), later = ['smooth', 'after_you', 'after_lines', 'armbands'];
const after = fs.readdirSync('core').filter(f => /^content.*\.go$/.test(f)).flatMap(f => [...fs.readFileSync('core/' + f, 'utf8').matchAll(/Key: *"(\w+)", (?:After|Slides|Stop)/g)].map(m => m[1])).filter(k => !later.includes(k)); // every scene before this act
const done = ['plot', 'hedge', 'hall', 'gate'];

module.exports = async ({shot, tap, wait, save, page}) => {
  const part = process.env.PART || 'map', EVERY = +process.env.EVERY || 2, night = +process.env.NIGHT || 3, won = part === 'after';
  let n = 0;
  const see = () => shot(`queue-${part}${process.env.ROAD || ''}${process.env.NIGHT || ''}${process.env.PAD ? 'pad' : ''}${process.env.TAG || ''}-${String(n++).padStart(2, '0')}`);
  const go = async (x, y, ms = 900) => { if (typeof x === 'string') { await page.keyboard.press(x); ms = y; } else if (x + y) await tap(x, y); await wait(ms); await see(); };
  await save({
    rank: 40, gold: 12500, supplies: 90, scrap: 30, crumbs: 41, met: [], heard: ['tides', 'starcrumbs', 'moods', 'floors', 'twice', 'pull', 'nods'], difficulty: process.env.HOW || 'easy',
    skills: ['basic_jab', 'basic_blade', 'basic_heavy', 'basic_guard', 'basic_kick', 'plot_fork', 'plot_tea', 'plot_turnip', 'plot_beans', 'plot_robe', 'hall_mallet', 'hall_air', 'hall_point', 'hall_hands', 'queue_stick', 'queue_after', 'queue_tip', 'queue_push', 'queue_rope', 'queue_turn'],
    loadout: JSON.parse(process.env.LOADOUT || '["queue_stick","queue_after","queue_tip","queue_rope","queue_turn"]'),
    nights: {pass: night - 1}, trips: process.env.AGAIN ? {pass: 1} : {}, host: {tidy_garden: 20, ring_once: 60, somebody_wins: 20},
    seen: [...seen, ...after, 'owed', 'yesterday', 'five_to_six', 'at_six', 'spare_bowl', 'found_her', 'shelf_home', 'another_morning', 'evenfield', 'one_name', 'both_papers', 'the_day_before', 'second_gate', 'first_row', ...(part !== 'land' ? ['smooth'] : []), ...(won ? ['after_you', ...(process.env.VISITS ? [] : ['after_lines'])] : []), ...(process.env.SEEN || '').split(',').filter(Boolean)],
    told: ['nets', 'dinner', 'ferry', 'lamp', 'shade', 'blanket', 'numbers', 'refund', 'awake', 'boxes', 'nose', 'footprints', 'towel', 'ripples', 'fence', 'halfhill', 'pies', 'cups', 'flying', 'door', 'supper_ready', 'august_hat', 'free_chair', 'tidy_garden', 'ring_once', 'somebody_wins'],
    challenges: [...before, 'lane', 'noon', 'supper', 'closing', 'shelf', ...done, ...(won ? ['pass'] : [])].map(i => i + '/boss'), finished: ['rounds', 'bay', 'guffaw', 'postoffice', 'yesterday', 'evenfield'],
  });
  await see();
  for (const t of JSON.parse(process.env.TAPS || '[]')) await go(...t);
  if (!process.env.HITS) return;
  const down = process.env.PAD ? i => page.keyboard.press(['1', '2', '3', '4'][i]) : i => tap([70, 207, 433, 570][i], 400); // also on the buttons of a scene
  const order = process.env.KEYS || '020103';
  for (let i = 0; i < +process.env.HITS; i++) {
    if (i % 6 === 0) await tap(process.env.ROAD === "hard" ? 480 : 160, 250);
    await down(+order[i % order.length]);
    await wait(+process.env.PACE || 300);
    if (i % EVERY === 0) await see();
  }
  for (const t of JSON.parse(process.env.LATER || '[]')) await go(...t);
};
