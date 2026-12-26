// From a hired scout to a skill and a gem in the equipment, the way a new player
// goes: by tapping, then with the keys of the handheld.
module.exports = async ({shot, tap, wait, save, page}) => {
  const go = async (x, y, ms = 2600) => { await tap(x, y); await wait(ms); };
  const key = async (...names) => { for (const n of names) { await page.keyboard.press(n); await wait(350); } };
  const mine = {rank: 3, gold: 200, supplies: 4, scouts: {fire: 1}, raw: {basic: 2, fire: 1}, scrap: 4};
  await save(mine);
  await shot('town');
  await go(460, 324);
  await go(485, 305); // cinder works
  await go(546, 436);
  await go(100, 430, 500); // hire a scout
  await shot('hired');
  await go(100, 430);
  await shot('pack');
  await go(320, 430);
  await shot('pack-open');
  await go(530, 180);
  await go(544, 430, 500); // equip
  await shot('pack-equipped');
  await wait(2500);
  await shot('pack-after');
  await go(550, 36); // continue
  await shot('back-at-the-area');
  await go(36, 36); await go(36, 36);
  await go(80, 425); // ship
  await go(529, 404); // equipment
  await shot('equipment');
  await go(544, 430);
  await shot('skills');
  await go(110, 235);
  await shot('skills-unfound');
  await go(36, 36);
  await go(544, 325); // add gem
  await shot('gems');
  await go(544, 430, 500);
  await shot('gems-equipped');
  await go(530, 235);
  await go(544, 430, 500); // not enough
  await shot('gems-refused');
  await go(36, 36);
  await shot('equipment-gem');
  await save({...mine, loot: 'fire'});
  await go(320, 430);
  await shot('pack-material');
  await save({...mine, loot: 'fire', scrapParts: 6, skills: ['fire_sear'], finds: ['fire_sear', 'fire_ash']});
  await go(320, 430);
  await shot('pack-double');
  await save({...mine, loot: 'fire', finds: ['fire_ash', 'fire_ash']});
  await key('a');
  await wait(1500);
  await shot('keys-pack');
  await key('ArrowRight', 'a');
  await shot('keys-pack-choice');
  await key('a');
  await shot('keys-pack-equipped');
  await key('a', 'ArrowDown', 'ArrowLeft', 'a', 'ArrowRight', 'a', 'a');
  await shot('keys-skills');
};
