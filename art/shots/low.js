// The third world. LOW picks a part, several of them can run at once:
// land (the flight and its story, map and town), forest, earth, frost, storm, bath (stories, words and a fight), hooks (loadouts), more (tins, stops, guide), end.
const before = ['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn', 'shadow', 'illusion', 'mesmer', 'hush'];
const seen = ['prologue/2', 'visit', 'shadow', 'magpie', 'ending', 'mask', 'duo', 'dusk', 'mayor', 'six', 'aria', 'tucked', 'steps', 'bunks', 'lullaby', 'bowls'];
const places = {forest: [300, 146], earth: [452, 122], frost: [560, 214], storm: [436, 290], bath: [302, 284]};
const scenes = ['bench', 'deep', '', 'chairs'], tale = ['nets', 'dinner', 'ferry', 'lamp'], order = Object.keys(places);

module.exports = async ({shot, tap, wait, save, page}) => {
  const part = process.env.LOW || 'land';
  let n = 0;
  const see = () => shot(`low-${part}-${String(n++).padStart(2, '0')}`);
  const story = async (times, at = [320, 200]) => { for (let i = 0; i < times; i++) { await wait(1300); await see(); await tap(...at); } };
  const profile = (steps, more = {}) => save({
    rank: 22 + steps, gold: 2500, supplies: 90, scrap: 30, host: {}, met: [], heard: ['tides'],
    skills: ['basic_jab', 'basic_blade', 'basic_heavy', 'basic_guard', 'basic_kick', 'storm_rain', 'earth_maul', 'frost_snowball', 'forest_vine', 'neon_uppercut'],
    seen: [...seen, 'low', ...scenes.slice(0, steps).filter(s => s && s !== 'chairs')], told: tale.slice(0, steps),
    challenges: [...before, ...order.slice(0, steps)].map(i => i + '/boss'), ...more,
  });
  if (part === 'land') {
    await profile(0, {seen});
    await tap(460, 324); await wait(900); await tap(546, 436);
    await story(9);
    await tap(178, 200); await wait(700); await see(); await tap(546, 436); await wait(900); await see();
    await tap(30, 30); await wait(600); await tap(237, 187); await wait(700); await see(); await tap(546, 436); await wait(400); await see();
  } else if (part === 'hooks') {
    await profile(3, {seen: [...seen, 'low', 'bench', 'deep']});
    await see();
    await tap(60, 420); await wait(700); await see();
    await tap(530, 400); await wait(700); await see();
    await tap(38, 124); await wait(700); await see();
    for (const at of [[160, 200], [530, 432], [320, 432], [200, 200], [530, 432], [36, 36], [60, 432]]) { await tap(...at); await wait(600); await see(); }
  } else if (part === 'more') { // tins, the board, what the village sells and says, the guide
    for (const [loot, find] of [['forest', 'forest_vine'], ['earth', 'earth_maul'], ['frost', 'frost_snowball'], ['storm', 'storm_rain']]) {
      await profile(4, {finds: [find, find], loot, heard: ['rivets', 'tides']});
      await see();
    }
    await profile(1);
    await tap(460, 324); await wait(900); await tap(254, 212); await wait(700); await see();
    for (let i = 0; i < 4; i++) { await tap(546, 436); await wait(2600); await see(); }
    await tap(178, 200); await wait(700); await tap(546, 436); await wait(900); await see();
    await tap(320, 200); await wait(700); await see();
    await profile(4, {met: []});
    await tap(448, 425); await wait(500);
    for (const at of [[160, 140], [470, 140], [470, 270], [160, 400], [470, 400]]) {
      await tap(...at); await wait(500); await see();
      for (let i = 0; i < 3; i++) { await tap(602, 36); await wait(500); await see(); }
      await tap(36, 36); await wait(500);
    }
  } else if (part === 'end') {
    await profile(5, {seen: [...seen, 'low', 'bench', 'deep', 'chairs', 'bath']});
    await story(16);
  } else {
    await profile(order.indexOf(part));
    await see();
    await tap(460, 324);
    await wait(900); await see();
    await tap(...places[part]); await wait(700); await see();
    await tap(546, 436); await wait(1200); await see();
    if (part !== 'bath') { await tap(530, 430); await wait(1600); await see(); }
    await story(8);
    if (part === 'bath') { await tap(530, 430); await wait(1600); await see(); }
    for (let i = 0; i < 26; i++) { await tap([70, 207, 433, 570][i % 4], 400); await wait(330); if (i % 3 === 1) await see(); }
  }
};
