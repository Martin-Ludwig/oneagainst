// The second world of the second saga. ROUNDS picks a part, several of them can run at once:
// land (the flight there), map, kitchen, crystal (briefing and a run), home (what is told on board after the crates in DONE).
// SEEN are scenes that were told already, ROAD=hard takes the harder road at every fork.
const before = ['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn', 'shadow', 'illusion', 'mesmer', 'hush', 'forest', 'earth', 'frost', 'storm', 'bath', 'square', 'alley', 'office', 'ring', 'parcel', 'mail', 'freight', 'drawer', 'doors', 'noses', 'july', 'thaw'];
const seen = ['prologue/2', 'visit', 'shadow', 'magpie', 'ending', 'mask', 'duo', 'dusk', 'parked', 'evening_lake', 'mayor', 'six', 'aria', 'tucked', 'steps', 'bunks', 'lullaby', 'bowls', 'low', 'bench', 'deep', 'chairs', 'bath', 'tide', 'dock', 'fist', 'nudge', 'whom', 'room', 'quarrel', 'promise', 'case', 'rollout', 'tipped', 'sandwich', 'suitcases', 'grey', 'thirteen', 'ring', 'verdict',
  'depot', 'ribbon', 'listening', 'barrel', 'search', 'letter', 'emil', 'owed', 'homeward', 'table', 'feast', 'august', 'fork', 'doorsteps', 'carrots', 'beach', 'doormat', 'towels', 'parlour', 'stamp1', 'stamp2', 'stamp3', 'glass', 'board', 'wet', 'nosenight'];
const places = {kitchen: [124, 188], crystal: [512, 180]};

module.exports = async ({shot, tap, wait, save}) => {
  const part = process.env.ROUNDS || 'map', done = (process.env.DONE || '').split(',').filter(Boolean);
  let n = 0;
  const see = () => shot(`rounds-${part}-${String(n++).padStart(2, '0')}`);
  const story = async (times, x = 320, y = 200) => { for (let i = 0; i < times; i++) { await wait(1300); await see(); await tap(x, y); } };
  await save({
    rank: 40, gold: 2500, supplies: 90, scrap: 30, host: {}, met: [], heard: ['tides'],
    skills: ['basic_jab', 'basic_blade', 'basic_heavy', 'basic_guard', 'basic_kick', 'storm_rain', 'earth_maul', 'frost_snowball', 'forest_vine', 'neon_uppercut'],
    seen: [...seen, ...(part === 'land' ? [] : ['rounds']), ...(process.env.SEEN || '').split(',').filter(Boolean)],
    told: ['nets', 'dinner', 'ferry', 'lamp', 'shade', 'blanket', 'numbers', 'refund', 'awake', 'boxes', 'nose', 'footprints', 'towel'],
    challenges: [...before, ...done].map(i => i + '/boss'), stops: (process.env.STOPS || '').split(',').filter(Boolean),
  });
  await see();
  if (part === 'home') { await tap(62, 424); for (let i = 0; i < (+process.env.LINES || 12); i++) { await wait(2300); await see(); await tap(320, 380); } return; }
  await tap(460, 324); await wait(900); await see();
  if (part === 'land') { await tap(546, 436); await wait(900); await see(); await tap(546, 436); await story(9); return; }
  if (part === 'map') { for (const p of [[512, 180], [124, 188], [222, 264], [344, 100], [232, 316], [430, 232]]) { await tap(...p); await wait(600); await see(); } await tap(546, 436); await wait(900); await see(); await wait(1600); await see(); return; }
  await tap(...places[part]); await wait(700); await see();
  await tap(546, 436); await wait(1200); await see();
  await tap(530, 430); await wait(1600); await see();
  await story(+process.env.LINES || 0);
  for (let i = 0; i < (+process.env.HITS || 60); i++) { if (process.env.ROAD) await tap(process.env.ROAD === 'hard' ? 480 : 160, 250); await tap([70, 207, 433, 570][[0, 2, 0, 1, 0, 3][i % 6]], 400); await wait(300); if (i % 2) await see(); }
  if (process.env.AFTER) { await wait(1500); await tap(320, 436); await wait(1500); await see(); await tap(540, 428); await story(+process.env.AFTER, 320, 436); }
};
