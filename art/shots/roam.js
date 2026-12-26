// Walks over the free map by finger and by keys, into the grass and a fight there, and
// on to the first gate.
module.exports = async ({page, shot, tap, wait, save}) => {
  await save({rank: 20, autoAttack: true, seen: ['ending'], challenges: ['basic/boss', 'fire/boss', 'wild/boss', 'ritual/boss', 'clockwork/boss', 'neon/boss', 'dawn/boss']});
  await tap(576, 430); // options
  await wait(400);
  await tap(320, 300); // prototypes
  await wait(300);
  await tap(320, 140);
  await wait(1200);
  await shot('start');
  await tap(130, 200); // into the grass
  await wait(900);
  await shot('grass1');
  await wait(500);
  for (let i = 0; i < 12; i++) {
    await tap(i % 2 ? 420 : 220, 240); // to and fro, until somebody comes
    await wait(350);
    await shot('burst' + i);
    await wait(350);
  }
  await wait(1500);
  await shot('fight');
  for (let i = 0; i < 40; i++) { await page.keyboard.press('1'); await wait(500); if (i % 5 === 0) await shot('fight' + i); }
  await shot('after');
  await tap(600, 30);
  await wait(300);
  await shot('map');
  await tap(312, 300); // to the gate
  await wait(9000);
  await shot('gate');
  await tap(30, 30);
  await wait(200);
  await shot('leave');
};
