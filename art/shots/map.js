// The map: a new, a middle and a finished saved game, by tapping and with keys.
module.exports = async ({shot, tap, wait, save, page}) => {
  const go = async (x, y) => { await tap(x, y); await wait(700); };
  const key = async (...names) => { for (const n of names) { await page.keyboard.press(n); await wait(550); } };
  const ids = ['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn'];
  await save({rank: 1});
  await go(460, 324); // explore
  await shot('map-new');
  await go(336, 108); // a shut one
  await go(546, 436);
  await shot('map-shut');
  await go(284, 322); // Millstead
  await shot('map-town');
  await go(546, 436);
  await wait(500);
  await shot('map-visit');
  await save({rank: 4, gold: 1234, supplies: 9, challenges: ids.slice(0, 3).map(i => i + '/boss')});
  await key('a');
  await shot('map-keys');
  await key('ArrowUp', 'ArrowRight', 'ArrowDown', 'ArrowDown');
  await shot('map-keys-bar');
  await key('ArrowUp', 'a');
  await shot('map-keys-go');
  await save({rank: 9, gold: 12345, supplies: 20, challenges: ids.map(i => i + '/boss')});
  await go(460, 324);
  await go(180, 152); // Highbough
  await shot('map-done');
};
