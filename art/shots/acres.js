// What nobody asks for on the free map: a crowd, a stray foe that runs away, firewood, and
// a long trip.
const acts = ['basic/boss', 'fire/boss', 'wild/boss', 'ritual/boss', 'clockwork/boss', 'neon/boss', 'dawn/boss'];
const jobs = [{zone: 0, chapter: 0, step: 0}, {zone: 1, chapter: 2, step: 0}, {zone: 2, chapter: 0, step: 0}, {zone: 3, chapter: 1, step: 0}];
const trip = more => ({seed: 7, sky: 'rain', long: true, jobs, phase: 2, at: {X: 27, Y: 41}, hp: 100, level: 5, beaten: 9,
  groups: [0, 2, 2, 2, 2, 2, 2, 2, 2, 2], done: [{X: 28, Y: 28}, {X: 32, Y: 15}, {X: 43, Y: 24}], quiet: 7, time: 0, finding: 0,
  crowd: {X: 15, Y: 13}, seller: {X: 30, Y: 12}, stray: {kind: 0, at: {X: 9, Y: 37}, hp: 100, met: 0}, ...more});
module.exports = async ({page, shot, tap, wait, save}) => {
  const go = async t => {
    await save({rank: 20, supplies: 5, gold: 900, seen: ['prologue/2', 'ending', 'fist', 'mask', 'duo', 'nudge', 'acres', 'words/gavel'], challenges: acts, acres: t && {trip: trip(t)}});
    await wait(1200); await tap(580, 30); await wait(1000);
    await tap(576, 430); await wait(400); await tap(320, 275); await wait(400); await tap(320, 120); await wait(700);
  };
  const press = async n => { for (let i = 0; i < n; i++) for (const x of [70, 207, 433, 570]) { await tap(x, 430); await wait(110); } };
  await go(); await shot('gate'); await tap(180, 430); await wait(300); await shot('long');
  await go({at: {X: 30, Y: 13}}); await shot('goes'); await tap(450, 430); await wait(1800); await shot('seller');
  await tap(320, 430); await wait(2500); await shot('sold'); for (let i = 0; i < 3; i++) { await tap(320, 430); await wait(900); }
  await tap(600, 30); await wait(300); await shot('map');
  await go({at: {X: 15, Y: 14}}); await tap(450, 430); await wait(1800); await shot('crowd');
  await tap(320, 430); await wait(2500); await press(4); await shot('crowdfight');
  await go({at: {X: 9, Y: 38}, stray: {kind: 0, at: {X: 9, Y: 37}, hp: 68, met: 0}}); // it runs away soon
  await tap(450, 430); await wait(1800); await shot('stray');
  await tap(320, 430); await wait(2500);
  for (let i = 0; i < 14; i++) { await press(1); await shot('stray' + i); }
};
