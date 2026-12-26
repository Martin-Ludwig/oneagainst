// The way through the menus, by tapping and then with the keys of the handheld.
module.exports = async ({shot, tap, wait, save, page}) => {
  const go = async (x, y) => { await tap(x, y); await wait(600); };
  const key = async (...names) => { for (const n of names) { await page.keyboard.press(n); await wait(350); } };
  await shot('story');
  for (let i = 0; i < 3; i++) await go(320, 300);
  await shot('new');
  await go(460, 324); // explore
  await shot('new-map');
  await go(546, 436); // go
  await shot('new-meadow');
  await save({rank: 3, xp: 90, gold: 65, supplies: 1, scouts: {fire: 2}, challenges: ['fire/burn', 'basic/boss'], imprints: {}});
  await go(460, 324);
  await go(546, 436); // go to cinder works, where the story goes on
  await shot('touch-supplies');
  await go(320, 430); // buy
  await shot('touch-bought');
  await save({rank: 3, xp: 90, gold: 165, supplies: 1, scouts: {fire: 2}, challenges: ['fire/burn', 'basic/boss']});
  await key('ArrowDown');
  await shot('keys-town');
  await key('ArrowUp', 'a');
  await shot('keys-map');
  await key('a');
  await shot('keys-supplies');
  await key('a');
  await shot('keys-ready');
  await key('b', 'y');
  await shot('keys-achievements');
  await key('b', 'b', 'ArrowDown', 'ArrowLeft', 'ArrowLeft', 'ArrowLeft', 'a', 'ArrowDown', 'ArrowDown', 'ArrowRight', 'ArrowRight', 'a');
  await shot('keys-equipment');
  await key('y', 'a', 'a');
  await shot('keys-skills');
  await key('b', 'ArrowDown', 'ArrowRight', 'a');
  await shot('keys-gems');
  await key('b', 'b', 'b', 'ArrowRight', 'ArrowRight', 'ArrowRight', 'ArrowRight', 'a');
  await shot('keys-options');
  await key('b', 'ArrowUp', 'a', 'ArrowLeft', 'ArrowLeft', 'a', 'a'); // back along the road to the meadow
  await wait(2500);
  await shot('keys-fight');
  await key('b');
  await shot('keys-give-up');
};
