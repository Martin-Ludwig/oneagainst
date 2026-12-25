// What a new player sees of effects and gems, and how older finds wait. The screen
// of a lesson needs a victory, so build a copy with foes of 1 HP to see it.
module.exports = async ({shot, tap, wait, save}) => {
  const go = async (x, y, ms = 700) => { await tap(x, y); await wait(ms); };
  const parts = (...ids) => ids.map(id => id + '/boss');
  const equipment = async () => { await go(80, 425); await go(529, 404); };
  await save({rank: 1, skills: ['basic_guard']});
  await go(460, 324);
  await go(546, 436);
  await shot('briefing-new');
  await go(36, 36); await go(36, 36);
  await equipment();
  await shot('equipment-new');
  await go(425, 100);
  await go(544, 430);
  await shot('skills-new');
  await go(320, 130);
  await shot('skills-asleep');
  await save({rank: 4, gold: 300, scrap: 9, challenges: parts('basic', 'fire', 'wild'),
    skills: ['basic_guard', 'wild_shell', 'neon_redline', 'fire_sunfall'], gems: {basic: 1}, sockets: {old_sword: 'basic'}});
  await equipment();
  await go(570, 100);
  await go(544, 430);
  await shot('old-finds');
  await go(602, 36); await go(602, 36); await go(602, 36);
  await shot('old-finds-last');
  await save({rank: 6, gold: 300, scrap: 9, raw: {basic: 2}, challenges: parts('basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn')});
  await equipment();
  await shot('equipment-gems');
  await go(544, 325);
  await shot('gems');
};
