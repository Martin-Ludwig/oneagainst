// Starts a fight in every area.
const areas = {meadow: [168, 338], cinder: [440, 334], jungle: [306, 222], graveyard: [336, 108], tower: [556, 200], neon: [466, 190]};

module.exports = async ({shot, tap, wait, save}) => {
  await save({rank: 20, gold: 99, supplies: 200});
  await tap(460, 324); // explore
  await wait(600);
  for (const [name, at] of Object.entries(areas)) {
    await tap(284, 322); // Millstead, because a chosen spot opens when it is tapped again
    await wait(200);
    await tap(...at);
    await wait(500);
    await tap(546, 436); // go
    await wait(800);
    await tap(530, 430); // start
    await wait(1700);
    await tap(70, 400); // strike
    await wait(900);
    await shot(name);
    await tap(30, 30); // give up
    await wait(250);
    await tap(320, 30);
    await wait(700);
    await tap(30, 30); // back to the map
    await wait(500);
  }
};
