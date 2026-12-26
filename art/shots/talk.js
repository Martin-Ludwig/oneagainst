// The window in which people talk: the prologue, somebody with a quest, a town, the
// words before a boss, and a button above the last line.
module.exports = async ({shot, tap, wait, save, page}) => {
  const go = async (x, y, ms = 700) => { await tap(x, y); await wait(ms); };
  await wait(600);
  await shot('prologue-runs');
  await go(320, 240, 300);
  await shot('prologue-there');
  await go(320, 240, 500);
  await shot('prologue-next');
  await save({rank: 4, gold: 432, supplies: 3, scrap: 9, seen: ['prologue_ship'], errands: [{key: 'flour', have: 15}, {key: 'clean'}, {key: 'rhythm', have: 47}], asked: 5});
  for (let i = 0; i < 3; i++) await go(600, 20, 900);
  await shot('town');
  await go(460, 324);
  await go(180, 152);
  await go(546, 436);
  await shot('village');
  await go(320, 200);
  await go(320, 270, 1500);
  await shot('quest-asks');
  await go(320, 240, 300);
  await shot('quest-asks-there');
  await go(600, 20);
  await go(320, 140, 2600);
  await shot('quest-thanks');
};
