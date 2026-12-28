// The info about a skill, from the list, the equipment and a booster pack.
module.exports = async ({shot, tap, wait, save, page}) => {
  const go = async (x, y, ms = 500) => { await tap(x, y); await wait(ms); };
  const key = async (...names) => { for (const n of names) { await page.keyboard.press(n); await wait(350); } };
  const beaten = (...ids) => ids.map(id => id + '/boss');
  const mine = {seen: ['prologue/2','prologue'], rank: 6, gold: 300, scrap: 9, raw: {basic: 2, fire: 2},
    skills: ['basic_guard', 'fire_kindling', 'fire_flash', 'ritual_call', 'ritual_howl', 'ritual_meal'],
    challenges: beaten('basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn')};
  await save({rank:1, seen:['prologue/2','prologue']});
  await go(64, 425);
  await shot('info-equipment-new');
  await go(42, 374);
  await shot('info-blade-new');
  await go(36, 36);
  await shot('info-equipment-again');
  await save(mine);
  await go(64, 425);
  await go(425, 100); // jewelry
  await go(544, 430);
  await shot('info-list');
  for (let i = 0; i < 9; i++) {
    await go([110, 320, 530][i % 3], i % 6 < 3 ? 130 : 235);
    await go(28, 322);
    await shot('info-jewelry-' + i);
    await go(36, 36);
    if (i === 5) await go(602, 36);
  }
  await key('Escape');
  await key('ArrowRight', 'a', 'a');
  await shot('info-keys-list');
  await key('y');
  await shot('info-keys');
  await key('y');
  await shot('info-keys-back');
  await save({...mine, loot: 'fire', finds: ['fire_gloves', 'fire_ash']});
  await go(320, 430, 2000);
  await shot('info-pack');
  await go(28, 322);
  await shot('info-from-pack');
};
