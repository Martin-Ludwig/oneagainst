// Ambush Survival from the prototypes: the alarm, a choice, the fight with helpers and the
// end. With AMBUSH=boss it plays on until the boss is there, which takes three minutes.
const acts = ['basic/boss', 'fire/boss', 'wild/boss', 'ritual/boss', 'clockwork/boss', 'neon/boss', 'dawn/boss'];

module.exports = async ({page, shot, tap, wait, save}) => {
  await save({rank: 20, supplies: 5, difficulty: 'easy', seen: ['prologue/2', 'ending', 'parry'], challenges: acts});
  for (let i = 0; i < 6; i++) { await tap(570, 30); await wait(450); } // what this game has not told yet
  await shot('menu');
  await tap(576, 430); await wait(400); // options
  await tap(320, 280); await wait(400); // prototypes
  await shot('prototypes');
  await tap(320, 433); await wait(1500);
  await shot('alarm');
  await page.keyboard.press('Escape'); await wait(500);
  await shot('gate');
  await tap(480, 430); await wait(2500);
  await shot('choice');
  await tap(320, 250); await wait(1200);
  await shot('fight_0');
  const end = process.env.AMBUSH === 'boss' ? 245 : 46;
  const start = Date.now();
  let i = 0;
  for (let next = 6; (Date.now() - start) / 1000 < end; i++) {
    const late = (Date.now() - start) / 1000 > 180; // X would begin again at the end
    await page.keyboard.press('' + (late ? 3 + i % 2 : 1 + i % 4)); await wait(250);
    await tap(320, 400); await wait(200);
    const now = (Date.now() - start) / 1000;
    if (now > next) { await shot('fight_' + Math.round(now)); next += late || end < 100 ? 5 : 12; }
    if (i % 8 === 0) await tap(320, 200); // a choice
  }
};
