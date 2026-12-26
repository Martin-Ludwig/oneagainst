// The two heroes: in town, on the map, in their equipment and in a fight, where the button decides who steps forward.
module.exports = async ({shot, tap, wait, save}) => {
  const ids = ['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn'];
  await save({rank: 12, gold: 500, supplies: 30, seen: ['prologue/2', 'visit', 'shadow', 'magpie', 'ending', 'tucked'], challenges: ids.map(i => i + '/boss')});
  for (let i = 0; i < 3; i++) { await tap(584, 30); await wait(500); } // past the evenings on board
  await shot('d-town');
  await tap(460, 324); await wait(900); await shot('d-map');
  await tap(168, 338); await wait(500); await tap(546, 436); await wait(800); await tap(530, 430); await wait(1200);
  await shot('d-mask'); await tap(320, 300); await wait(900); await tap(320, 300); await wait(1200); await shot('d-duo');
  await tap(320, 300); await wait(3000); await shot('d-stand');
  for (let i = 0; i < 12; i++) {
    await tap([70, 70, 207, 70, 433, 570][i % 6], 400);
    for (let k = 0; k < 4; k++) { await wait(130); await shot(`d-f${String(i).padStart(2, '0')}${k}`); }
    await wait(250);
  }
};
