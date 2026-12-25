// The equipment, the imprints and the workshop, with a game saved before 0.15.
const old = {
  rank: 4, gold: 900, supplies: 9, scrap: 7, raw: {basic: 2, fire: 1, wild: 3}, gems: {basic: 1, fire: 1, ritual: 1},
  skills: ['fire_gloves', 'fire_sunfall', 'wild_croc', 'ritual_ward', 'ritual_howl'],
  loadout: ['basic_blade', 'basic_breather', 'fire_sunfall', 'ritual_ward'],
  sockets: {basic_blade: 'basic', basic_breather: 'ritual', fire_sunfall: 'fire', basic_jab: ''},
};
module.exports = async ({shot, tap, wait, save, page}) => {
  const go = async (x, y) => { await tap(x, y); await wait(700); };
  await save(old);
  await shot('town');
  await go(210, 400); // equipment
  for (const i of [0, 1, 2, 3]) { if (i) await go(146 + 141 * i, 130); await shot('piece-' + i); }
  await go(544, 325); // gems
  await shot('workshop');
  await go(36, 36);
  await go(544, 430); // imprint
  await shot('imprint-armor');
  await go(600, 40);
  await shot('imprint-armor-2');
  // From now on a skill has to be imprinted.
  const saved = JSON.parse(await page.evaluate(() => localStorage.getItem('oneagainst.save') || 'null')) || old;
  await save({...saved, imprints: {old_sword: ['basic_blade', 'basic_jab'], plain_amulet: ['basic_poison'], work_gloves: ['basic_blood'], dented_armor: ['basic_kick']},
    scrap: 7, loadout: ['basic_blade', 'basic_blood', 'basic_poison', 'basic_kick'], practice: ['neon_pistol', 'frost_bath', 'storm_eye', 'storm_kite']});
  await go(210, 400);
  await go(146, 130); // a second tap opens the piece
  await go(530, 130);
  await shot('price');
  await go(544, 430);
  await shot('imprinted');
  await go(36, 36);
  await go(428, 130);
  await go(544, 430);
  await go(530, 130);
  await shot('price-great');
  await go(36, 36);
  await go(36, 36);
  await go(415, 400); // training
  await shot('training');
  await go(170, 36);
  await go(569, 130);
  await shot('training-equipment');
  await go(544, 430);
  await shot('training-skills');
};
