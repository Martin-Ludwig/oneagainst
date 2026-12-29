// The boss rush: shut among the achievements, open, a fight, the end of it, and the trial
// among the prototypes.
const acts = ['basic/boss', 'fire/boss', 'wild/boss', 'ritual/boss', 'clockwork/boss', 'neon/boss', 'dawn/boss'];
const seen = ['prologue/2', 'ending', 'fist', 'mask', 'duo', 'nudge', 'acres', ...['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn'].map(a => 'words/' + a)];
module.exports = async ({page, shot, tap, wait, save}) => {
  const game = async (more) => {
    await save({rank: 6, supplies: 5, gold: 900, difficulty: 'normal', seen: [...seen, 'parry'], challenges: acts, ...more});
    for (let i = 0; i < 6; i++) { await tap(570, 30); await wait(450); } // what this game has not told yet
  };
  const trophies = async () => { await tap(460, 324); await wait(900); await tap(416, 436); await wait(500); };
  await game({});
  await trophies();
  await shot('shut');
  await tap(520, 36); await wait(300); await shot('why');
  await game({rushes: {green: 0, 'green/tired': 200e9}});
  await trophies();
  await shot('open');
  await tap(520, 36); await wait(900); await shot('rush');
  await tap(320, 110); await wait(300); await shot('tired');
  await tap(520, 110); await wait(300); await shot('nerves');
  await tap(114, 110); await wait(200);
  await tap(450, 430); await wait(1500); await shot('fight');
  await page.keyboard.press('Escape'); await wait(200);
  await tap(30, 30); await wait(200); await tap(320, 36); await wait(900); await shot('lost');
  await game({});
  await tap(576, 430); await wait(400); await tap(320, 300); await wait(300); await shot('prototypes');
  await tap(320, 256); await wait(700); await shot('trial');
};
