// The signs of what the player collects: the map, the chart, the quests and what everything is for.
module.exports = async ({shot, tap, wait, save, page}) => {
  const go = async (x, y) => { await tap(x, y); await wait(600); };
  const key = async (...names) => { for (const n of names) { await page.keyboard.press(n); await wait(500); } };
  const acts = ['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn', 'shadow'];
  await save({rank: 9, xp: 120, gold: 12310, supplies: 13, favours: 17, scrap: 10, raw: {basic: 2, ritual: 3}, told: ['stars'], heard: ['village'],
    seen: ['prologue/2', 'visit', 'shadow', 'magpie', 'ending', 'mask', 'duo', 'dusk', 'fist', 'nudge', 'whom', 'room', 'quarrel'],
    challenges: acts.map(i => i + '/boss'), errands: [{key: 'hat', have: 4}, {key: 'moon'}, {key: 'button', have: 20}], asked: 5});
  await go(460, 324);
  for (let i = 0; i < 6; i++) await go(590, 31); // skip what is told, that ends in the main menu
  await go(460, 324);
  await wait(600);
  await shot('map-now');
  await go(150, 30);
  await wait(1200);
  await shot('chart');
  await tap(100, 262); await wait(600);
  await go(546, 436);
  await wait(1500);
  await shot('map');
  await go(214, 306); // Green Meadow
  await shot('area');
  await go(416, 436);
  await shot('cups');
  await go(36, 36);
  await go(546, 436);
  await wait(500);
  await shot('briefing');
  await go(36, 36);
  await go(36, 36);
  await go(320, 424); // the village
  await shot('village');
  await go(320, 200);
  await shot('quests');
  await go(606, 34);
  await shot('purse');
  await key('b');
  await shot('quests-keys');
};
