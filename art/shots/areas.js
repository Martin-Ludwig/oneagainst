// Starts a fight in every area: three to a page, in the order of the list.
const areas = ['meadow', 'cinder', 'jungle', 'graveyard', 'tower', 'neon'];

module.exports = async ({shot, tap, wait, save}) => {
  await save({rank: 20, gold: 99, supplies: 200});
  for (const [i, name] of areas.entries()) {
    await tap(70, 400); // explore
    await wait(600);
    for (let page = 0; page < Math.floor(i / 3); page++) { await tap(530, 440); await wait(500); }
    await tap(110 + i % 3 * 210, 250);
    await wait(800);
    await tap(320, 430); // start
    await wait(1700);
    await tap(70, 400); // strike
    await wait(900);
    await shot(name);
    await tap(30, 30); // give up
    await wait(250);
    await tap(320, 30);
    await wait(700);
  }
};
