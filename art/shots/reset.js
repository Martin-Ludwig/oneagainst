// The options and the question before the saved game is deleted.
module.exports = async ({shot, tap, wait, save, page}) => {
  await save({rank: 7, gold: 300, supplies: 5, autoAttack: true});
  await tap(560, 420); await wait(500); await shot('options');
  await tap(320, 360); await wait(500); await shot('question');
  await page.keyboard.press('ArrowUp'); await wait(300); await shot('question-keys');
  await tap(320, 250); await wait(1500); await shot('story');
  console.log('saved:', JSON.stringify(await page.evaluate(() => localStorage.getItem('oneagainst.save'))));
  await tap(600, 30); await wait(1500); await shot('town');
  console.log('saved:', await page.evaluate(() => localStorage.getItem('oneagainst.save')));
};
