// The modes among the prototypes: the choice of the area, a crowd, a boss that leaves and
// comes back, and the end of it.
const acts = ['basic/boss', 'fire/boss', 'wild/boss', 'ritual/boss', 'clockwork/boss', 'neon/boss', 'dawn/boss'];
const seen = ['prologue/2', 'ending', 'fist', 'mask', 'duo', 'nudge', 'acres', ...['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn'].map(a => 'words/' + a)];
module.exports = async ({page, shot, tap, wait, save}) => {
  const enter = async (y) => {
    await save({rank: 6, supplies: 5, gold: 900, seen, challenges: acts});
    await wait(1200); await tap(580, 30); await wait(1000); // the scene after the act
    await tap(576, 430); await wait(400); await tap(320, 275); await wait(300);
    if (y === 275) await shot('prototypes');
    await tap(320, y); await wait(1200);
  };
  const press = async (n) => { for (let i = 0; i < n; i++) for (const x of [70, 207, 433, 570]) { await tap(x, 430); await wait(120); } };
  await enter(275);
  await shot('crowd');
  await tap(320, 430); await tap(450, 430); await wait(2600); await shot('crowd1');
  for (let i = 2; i < 9; i++) { await press(5); await shot('crowd' + i); }
  await enter(354);
  await tap(370, 140); await wait(300); await shot('feud');
  await tap(450, 430); await wait(2500);
  for (let i = 1; i < 26; i++) { await press(3); await shot('feud' + i); }
  await page.keyboard.press('Escape'); await wait(200);
  await tap(30, 30); await wait(200); await tap(320, 36); await wait(900); await shot('lost');
};
