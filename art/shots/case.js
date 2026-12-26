// The fourth world. CASE picks a part, several of them can run at once:
// land (the flight and its story, map and town), square, alley, office (stories, words and a fight), more (tins, stops, the board), end.
// BOSS=1 goes on to the boss.
const before = ['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn', 'shadow', 'illusion', 'mesmer', 'hush', 'forest', 'earth', 'frost', 'storm', 'bath'];
const seen = ['prologue/2', 'visit', 'shadow', 'magpie', 'ending', 'mask', 'duo', 'dusk', 'mayor', 'six', 'aria', 'tucked', 'steps', 'bunks', 'lullaby', 'bowls', 'low', 'bench', 'deep', 'chairs', 'bath', 'tide', 'dock'];
const places = {square: [336, 318], alley: [500, 238], office: [520, 122]};
const scenes = ['rollout', 'tipped', 'sandwich'], tale = ['shade', 'blanket', 'numbers'], order = Object.keys(places);

module.exports = async ({shot, tap, wait, save, page}) => {
  const part = process.env.CASE || 'land';
  let n = 0;
  const see = () => shot(`case-${part}-${String(n++).padStart(2, '0')}`);
  const story = async (times, at = [320, 200]) => { for (let i = 0; i < times; i++) { await wait(1300); await see(); await tap(...at); } };
  const profile = (steps, more = {}) => save({
    rank: 27 + steps, gold: 2500, supplies: 90, scrap: 30, host: {}, met: [], heard: ['tides'],
    skills: ['basic_jab', 'basic_blade', 'basic_heavy', 'basic_guard', 'basic_kick', 'storm_rain', 'earth_maul', 'frost_snowball', 'forest_vine', 'neon_uppercut'],
    seen: [...seen, 'case', ...scenes.slice(0, steps)], told: ['nets', 'dinner', 'ferry', 'lamp', ...tale.slice(0, steps)],
    challenges: [...before, ...order.slice(0, steps)].map(i => i + '/boss'), ...more,
  });
  if (part === 'land') {
    await profile(0, {seen});
    await see(); await tap(460, 324); await wait(900); await see(); await tap(546, 436);
    await story(9);
    await tap(178, 256); await wait(700); await see(); await tap(546, 436); await wait(900); await see();
  } else if (part === 'more') {
    await profile(1, {met: ['last', 'tree'], materials: {}});
    await see(); await tap(460, 324); await wait(900); await see(); await tap(250, 300); await wait(700); await see(); await tap(546, 436); await wait(900); await see();
  } else if (part.startsWith('find')) { // the scenes after a boss, find0 to find2
    const i = +part.slice(4);
    await profile(i, {challenges: [...before, ...order.slice(0, i + 1)].map(i => i + '/boss')});
    await tap(460, 324); await wait(900); await story(8);
  } else {
    await profile(order.indexOf(part));
    await see();
    await tap(460, 324);
    await wait(900); await see();
    await tap(...places[part]); await wait(700); await see();
    await tap(546, 436); await wait(1200); await see();
    await tap(530, 430); await wait(1600); await see();
    await story(3);
    for (let i = 0; i < 40; i++) { await tap([70, 207, 433, 570][[0, 2, 0, 1, 0, 3][i % 6]], 400); await wait(330); await see(); }
  }
};
