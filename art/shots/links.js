// Links between skills: in the list, in the info, in the equipment and on the buttons of a fight.
module.exports = async ({shot, tap, wait, save}) => {
  const go = async (x, y, ms = 500) => { await tap(x, y); await wait(ms); };
  const ids = ['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn'];
  const mine = {rank: 12, gold: 500, supplies: 30, scrap: 20, seen: ['prologue/2', 'visit', 'shadow', 'magpie', 'ending', 'tucked'],
    skills: ['wild_croc', 'basic_cry', 'wild_viper', 'wild_bear', 'neon_pistol', 'neon_glitch', 'clock_oil', 'basic_guard'],
    loadout: ['neon_pistol', 'wild_bear', 'wild_croc', 'wild_roar'], challenges: ids.map(i => i + '/boss')};
  mine.skills.push('wild_roar');
  await save(mine);
  for (let i = 0; i < 3; i++) await go(584, 30);
  await shot('l-town');
  await go(80, 425); await go(529, 404);
  await go(425, 100); await shot('l-equipment');
  await go(544, 430); await shot('l-list');
  await go(28, 322); await shot('l-info');
  await save(mine);
  for (let i = 0; i < 3; i++) await go(584, 30);
  await go(460, 324, 900); await go(168, 338); await go(546, 436, 800); await go(530, 430, 1200);
  for (let i = 0; i < 4; i++) await go(320, 300, 1200);
  await wait(2000);
  const next = async name => { await wait(300); await shot(name); };
  for (let i = 0; i < 9; i++) await go(70, 400, 420); // energy
  await go(570, 400, 200); await next('l-ready'); // Rage makes the bite stronger
  await go(439, 400, 900);
  for (let i = 0; i < 4; i++) { await shot('l-bite' + i); await wait(120); }
};
