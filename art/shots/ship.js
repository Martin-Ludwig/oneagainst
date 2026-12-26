// The ship: an old and a new saved game, by tapping and with keys. The scene of
// a part needs a victory, so this plays the first area until its boss falls.
module.exports = async ({shot, tap, wait, save, page}) => {
  const go = async (x, y) => { await tap(x, y); await wait(700); };
  const key = async (...names) => { for (const n of names) { await page.keyboard.press(n); await wait(350); } };
  const parts = (...ids) => ids.map(id => id + '/boss');
  await go(580, 36); // skip the story
  await shot('ship-new');
  await go(240, 425);
  await shot('ship-none');
  await save({rank: 3, challenges: parts('basic', 'fire', 'ritual')});
  await shot('ship-half');
  await go(240, 425);
  await shot('ship-found');
  await go(520, 260); // the core
  await shot('ship-missing');
  await go(520, 260);
  await shot('ship-where');
  await go(36, 36);
  await go(460, 324);
  await shot('ship-areas');
  await save({rank: 9, challenges: parts('basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon')});
  await key('ArrowDown', 'ArrowLeft', 'ArrowLeft', 'ArrowLeft', 'a', 'ArrowRight', 'ArrowDown');
  await shot('ship-keys');
};
