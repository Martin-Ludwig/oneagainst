// The fifth world. DEPOT picks a part, several of them can run at once:
// land (the flight there, map), moon, dream, sea (briefing and a fight), search, end (the last fight and what comes after it), home (ship and the way there).
const before = ['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn', 'shadow', 'illusion', 'mesmer', 'hush', 'forest', 'earth', 'frost', 'storm', 'bath', 'square', 'alley', 'office', 'ring'];
const seen = ['prologue/2', 'visit', 'shadow', 'magpie', 'ending', 'mask', 'duo', 'dusk', 'parked', 'evening_lake', 'mayor', 'six', 'aria', 'tucked', 'steps', 'bunks', 'lullaby', 'bowls', 'low', 'bench', 'deep', 'chairs', 'bath', 'tide', 'dock', 'fist', 'nudge', 'whom', 'room', 'quarrel', 'promise', 'case', 'rollout', 'tipped', 'sandwich', 'suitcases', 'grey', 'thirteen', 'ring', 'verdict'];
const places = {moon: [330, 170], dream: [552, 150], sea: [446, 288], end: [250, 302]};
const steps = {land: 0, moon: 0, dream: 1, sea: 2, search: 2, end: 3, home: 1};
const ids = ['parcel', 'mail', 'freight'], visits = ['ribbon', 'listening', 'barrel'], tale = ['refund', 'awake', 'boxes'];

module.exports = async ({shot, tap, wait, save, page}) => {
  const part = process.env.DEPOT || 'moon', done = steps[part];
  let n = 0;
  const see = () => shot(`depot-${part}-${String(n++).padStart(2, '0')}`);
  const story = async (times, at = [320, 200]) => { for (let i = 0; i < times; i++) { await wait(1300); await see(); await tap(...at); } };
  const fresh = part === 'land' ? [] : ['depot', ...visits.slice(0, done)];
  await save({
    rank: 34, gold: 2500, supplies: 90, scrap: 30, host: {}, met: [], heard: ['tides'],
    skills: ['basic_jab', 'basic_blade', 'basic_heavy', 'basic_guard', 'basic_kick', 'storm_rain', 'earth_maul', 'frost_snowball', 'forest_vine', 'neon_uppercut'],
    seen: [...seen, ...fresh, ...(part === 'sea' ? ['search'] : [])],
    told: ['nets', 'dinner', 'ferry', 'lamp', 'shade', 'blanket', 'numbers', ...tale.slice(0, done)],
    challenges: [...before, ...ids.slice(0, done)].map(i => i + '/boss'),
  });
  await see();
  if (part === 'home') {
    await tap(62, 424); await wait(900); await see(); await tap(110, 262); await wait(300); await see();
    return;
  }
  await tap(460, 324); await wait(900); await see();
  if (part === 'land') {
    await tap(546, 436); await wait(900); await see(); await tap(546, 436); await story(12);
    return;
  }
  await tap(...places[part === 'search' ? 'sea' : part]); await wait(700); await see();
  await tap(546, 436); await wait(1200); await see();
  if (done > 1) { await tap(236, 330); await wait(300); await see(); }
  await tap(530, 430); await wait(1600); await see();
  if (part === 'search') { for (const x of [70, 194, 318, 442, 566]) { await tap(x, 270); await wait(500); await see(); } await tap(320, 200); await wait(300); await see(); await wait(500); await see(); return; }
  await story(part === 'end' ? 7 : 0);
  for (let i = 0; i < 60; i++) { await tap([70, 207, 433, 570][[0, 2, 0, 1, 0, 3][i % 6]], 400); await wait(300); if (i % 2) await see(); }
};
