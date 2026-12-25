// The stops on the roads of the map, by tapping and with keys.
module.exports = async ({shot, tap, wait, save, page}) => {
  const go = async (x, y) => { await tap(x, y); await wait(700); };
  const key = async (...names) => { for (const n of names) { await page.keyboard.press(n); await wait(550); } };
  await save({rank: 2, challenges: ['basic/boss']});
  await go(460, 324); // explore
  await shot('stops-new');
  await go(348, 328); // the bottle
  await shot('stops-hint');
  await go(546, 436); // look
  await shot('stops-found');
  await wait(3000);
  await go(546, 436);
  await shot('stops-again');
  await save({rank: 5, gold: 40, supplies: 2, stops: ['bottle'], challenges: ['basic/boss', 'fire/boss', 'wild/boss', 'ritual/boss']});
  await key('a');
  await shot('stops-keys');
  for (const [i, name] of ['ArrowLeft', 'ArrowLeft', 'ArrowLeft', 'ArrowLeft'].entries()) {
    await key(name);
    await shot('stops-keys-' + i);
  }
  await key('a');
};
