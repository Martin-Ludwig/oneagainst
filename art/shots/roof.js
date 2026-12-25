// The finale: closed and open on the map, the talk before the fight, the fight itself and what follows.
module.exports = async ({shot, tap, wait, save, page}) => {
  const go = async (x, y, ms=700) => { await tap(x, y); await wait(ms); };
  const ids = ['basic','fire','wild','ritual','clockwork','neon'];
  await save({rank: 9, gold: 1234, supplies: 9, challenges: ids.slice(0,5).map(i=>i+'/boss')});
  await go(460,324); await go(556,106); await go(546,436,500); await shot('r-shut');
  await save({rank: 9, gold: 1234, supplies: 9, challenges: ids.map(i=>i+'/boss')});
  await shot('r-town');
  const key = async (...n) => { for (const k of n) { await page.keyboard.press(k); await wait(450); } };
  await key('a'); await wait(800); await shot('r-card');
  await key('a'); await shot('r-brief');
  await key('a'); await wait(1200);
  for (let i = 0; i < 5; i++) { await shot('r-talk'+i); await key('a'); await wait(900); }
  await wait(900); await shot('r-intro');
  for (let i = 0; i < 70; i++) { // plays badly on purpose, so that something is sold
    await tap([70,207,433,570][[0,0,0,1,0,0,2,0,3,0][i%10]], 400); await wait(430);
    if (i % 2) await shot('r-fight'+String(i).padStart(2,'0'));
  }
};
