// Pauses a fight, by tapping and then with the keys.
module.exports = async ({shot, tap, wait, save, page}) => {
  const key = async name => { await page.keyboard.press(name); await wait(250); };
  await save({rank: 20, gold: 99, supplies: 200});
  await tap(460, 324); // explore
  await wait(600);
  await tap(284, 322); // Millstead
  await wait(200);
  await tap(440, 334); // Cinder Works
  await wait(500);
  await tap(546, 436); // go
  await wait(800);
  await tap(530, 430); // start
  await wait(900);
  await shot('intro');
  await wait(1200);
  await tap(70, 400); // strike
  await wait(200);
  await shot('fight');
  await tap(604, 30);
  await wait(300);
  await shot('paused');
  await wait(1500);
  await shot('paused-later'); // the same picture
  await tap(320, 226); // continue
  await wait(300);
  await shot('on');
  await key('p');
  await shot('keys-paused');
  await key('p');
  await shot('keys-on');
  await key('p');
  await key('ArrowDown');
  await key('a'); // give up
  await wait(600);
  await shot('gone');
};
