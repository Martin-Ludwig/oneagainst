// The question at the start, the options, and heavy moves on Normal.
module.exports = async ({shot, tap, wait, save, page}) => {
  await page.evaluate(() => localStorage.clear());
  await page.reload();
  await wait(3500);
  await tap(320, 240);
  await wait(700);
  await shot('question');
  await tap(320, 316); // normal
  await wait(700);
  await save({difficulty: 'normal', seen: ['prologue/2'], autoAttack: true});
  await tap(576, 436); // options
  await wait(500);
  await shot('options');
  await save({difficulty: 'normal', seen: ['prologue/2'], autoAttack: true});
  await tap(460, 324);
  await wait(600);
  await tap(546, 436);
  await wait(600);
  await tap(546, 436);
  await wait(3500);
  for (let i = 0; i < 90; i++) { // some of the presses are perfect
    await tap(70, 390);
    await wait(60 + i * 37 % 330);
    await shot(`fight-${String(i).padStart(2, '0')}`);
  }
};
