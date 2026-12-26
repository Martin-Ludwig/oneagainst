// The lunch tin of the scouts: closed, on its way, and with a new skill, a double and
// parts that become scrap. The pictures of the way depend on how fast the browser is.
module.exports = async ({shot, tap, wait, save, page}) => {
  const old = {seen: ['prologue/2'], rank: 5, gold: 300, scrap: 4, raw: {fire: 1}, challenges: ['basic/boss', 'fire/boss'], skills: ['basic_guard', 'fire_ash'], heard: ['rivets']};
  for (const set of ['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon']) {
    await save({...old, finds: ['basic_guard', 'fire_ash'], loot: set});
    await shot('closed-' + set);
  }
  await save({...old, scrapParts: 7, finds: ['fire_ash', 'fire_sear'], loot: 'fire', heard: []});
  await shot('first');
  await tap(320, 430);
  for (let i = 0; i < 24; i++) { await wait(60); await shot('way-' + String(i).padStart(2, '0')); }
  await wait(4000);
  await shot('open');
  await tap(214, 130);
  await wait(300);
  await shot('double');
  await save({...old, finds: ['fire_sear', 'fire_haze'], loot: 'fire'});
  await page.keyboard.press('ArrowDown');
  await wait(300);
  await shot('keys-closed');
  await page.keyboard.press('Enter');
  await wait(300);
  await page.keyboard.press('Enter');
  await wait(300);
  await shot('keys-open');
};
