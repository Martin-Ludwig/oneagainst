// The free roam: choosing the weather, walking by finger, a talk, the large map, the last
// foe and the chest. The trips are saved ones, so that nothing has to be won first.
const acts = ['basic/boss', 'fire/boss', 'wild/boss', 'ritual/boss', 'clockwork/boss', 'neon/boss', 'dawn/boss'];
const trip = (more) => ({seed: 7, sky: 'rain', jobs: [{zone: 0, chapter: 0, step: 0}, {zone: 1, chapter: 2, step: 0}, {zone: 3, chapter: 1, step: 0}],
  phase: 0, at: {X: 27, Y: 41}, hp: 100, level: 3, beaten: 9, groups: [0, 2, 2, 2, 2, 2, 2, 2, 2, 2], done: [], quiet: 7, time: 0, finding: 0, ...more});
const gates = [{X: 28, Y: 28}, {X: 32, Y: 15}];

module.exports = async ({page, shot, tap, wait, save}) => {
  const game = (acres, more) => save({rank: 20, supplies: 5, autoAttack: true, seen: ['prologue/2', 'ending', 'acres', 'words/gavel'], challenges: acts, acres, ...more});
  const enter = async () => {
    await tap(576, 430); await wait(400); // options
    await tap(320, 300); await wait(300); // prototypes
    await tap(320, 140); await wait(500);
  };
  const go = async (t, chest) => { await game({trip: trip(t), ...chest}); await enter(); await shot('gate' + (t.phase || 0)); await tap(450, 430); await wait(1500); };

  await game({});
  await enter();
  await shot('weather');
  await tap(320, 110); await wait(200); await shot('drought');
  await tap(530, 110); await wait(200); await shot('moon');
  await tap(320, 430); await wait(1500); await shot('start');

  const open = {phase: 2, done: gates};
  await go({...open, at: {X: 12, Y: 36}});
  await shot('giver');
  await tap(320, 430); await wait(400); await shot('talk');
  await tap(320, 430); await wait(400); await tap(320, 430); await wait(400); await shot('search');
  await tap(600, 30); await wait(300); await shot('map');
  await go({...open, sky: 'moon', at: {X: 45, Y: 5}, jobs: [{zone: 0, chapter: 2, step: 3}, {zone: 1, chapter: 0, step: 1}, {zone: 3, chapter: 0, step: 1}]});
  await shot('doorman');
  await go({...open, sky: 'drought', at: {X: 27, Y: 22}, jobs: [{zone: 0, chapter: 2, step: 3}, {zone: 1, chapter: 0, step: 1}, {zone: 3, chapter: 0, step: 1}]});
  await shot('door');
  await go({...open, sky: 'drought', at: {X: 42, Y: 22}, jobs: [{zone: 0, chapter: 2, step: 3}, {zone: 1, chapter: 2, step: 1}, {zone: 3, chapter: 0, step: 1}]});
  await shot('bigfire');
  const last = [{zone: 0, chapter: 2, step: 3}, {zone: 1, chapter: 0, step: 3}, {zone: 3, chapter: 0, step: 3}];
  await go({phase: 3, done: gates, at: {X: 31, Y: 22}, jobs: last});
  await shot('last');
  await tap(320, 430); await wait(4500); await shot('fight1');
  for (let i = 0; i < 24; i++) { await page.keyboard.press('' + (1 + i % 4)); await wait(400); if (i % 4 === 0) await shot('fight_' + i); }
  for (const [name, misses] of [['haul', 0], ['found', 40]]) {
    await go({phase: 4, done: gates, at: {X: 31, Y: 22}, jobs: last, time: 812e9}, {misses});
    await tap(320, 430); await wait(1200); await shot('opens');
    await wait(1800); await shot(name);
  }
  await tap(320, 430); await wait(900); await shot('tin');
};
