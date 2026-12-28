// The guide in the main menu: for a new player, in the middle of the way and after
// the first act, by tapping and with the keys of the handheld.
module.exports = async ({shot, tap, wait, save, page}) => {
  const go = async (x, y, ms = 500) => { await tap(x, y); await wait(ms); };
  const key = async (...names) => { for (const n of names) { await page.keyboard.press(n); await wait(300); } };
  const beaten = (...ids) => ids.map(id => id + '/boss');
  const chapters = {fights: [160, 140], effects: [470, 140], skills: [160, 270], foes: [470, 270], areas: [160, 400], travel: [470, 400]};
  const read = async (name, pages) => {
    for (const [chapter, at] of Object.entries(chapters)) {
      await go(...at);
      for (let i = 0; i < (pages[chapter] || 1); i++) {
        if (i > 0) await go(602, 36);
        await shot(`guide-${name}-${chapter}-${i}`);
      }
      await go(36, 36);
    }
  };
  await save({rank: 1, met: ['hopper']});
  await shot('guide-town');
  await go(448, 425);
  await shot('guide-new');
  await read('new', {});
  await save({rank: 3, challenges: beaten('basic', 'fire'), skills: ['basic_guard', 'fire_kindling'], met: ['spider']});
  await wait(3000);
  await go(448, 425);
  await shot('guide-midway');
  await read('midway', {fights: 3, foes: 4, skills: 2, travel: 3});
  await key('ArrowDown', 'ArrowRight', 'a', 'r', 'ArrowDown', 'ArrowRight');
  await shot('guide-keys');
  await save({rank: 7, challenges: beaten('basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn')});
  await wait(3000);
  await go(448, 425);
  await go(...chapters.foes);
  for (let i = 0; i < 4; i++) {
    for (let j = 0; j < 6; j++) {
      await go([110, 320, 530][j % 3], j < 3 ? 130 : 235);
      await shot(`guide-foe-${i}-${j}`);
    }
    await go(602, 36);
  }
  await go(36, 36); await go(...chapters.effects); await go(320, 130);
  await shot('guide-effect');
};
