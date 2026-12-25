// The finale: the closed card, the open one and the talk before the fight, with keys.
module.exports = async ({shot, tap, wait, save, page}) => {
  const go = async (x, y, ms=700) => { await tap(x, y); await wait(ms); };
  const ids = ['basic','fire','wild','ritual','clockwork','neon'];
  await save({rank: 9, gold: 1234, supplies: 9, challenges: ids.slice(0,5).map(i=>i+'/boss')});
  await go(460,324); await go(580,435); await go(580,435,1200);
  await go(320, 250, 500); await shot('r-shut');
  await save({rank: 9, gold: 1234, supplies: 9, challenges: ids.map(i=>i+'/boss')});
  await shot('r-town');
  const key = async (...n) => { for (const k of n) { await page.keyboard.press(k); await wait(450); } };
  await key('a','r','r'); await wait(800); await shot('r-card');
  await key('a'); await shot('r-brief');
  await key('a'); await wait(1500); await shot('r-meet');
  await key('a'); await wait(900); await shot('r-intro'); await wait(1500);
};
