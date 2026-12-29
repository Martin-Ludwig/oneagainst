// Where gems are added: the sign of the smith, the piece with room for one, the list,
// and the equipment, which only shows them. GEMS=poor has no shards.
const bosses = ['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn', 'shadow', 'illusion', 'mesmer', 'hush', 'forest'];
const seen = ['prologue/2', 'visit', 'shadow', 'magpie', 'ending', 'mask', 'duo', 'dusk', 'parked', 'evening_lake', 'mayor', 'six', 'aria', 'tucked', 'steps', 'bunks', 'lullaby', 'bowls', 'low', 'bench'];

module.exports = async ({shot, tap, wait, save}) => {
  const part = process.env.GEMS || 'room';
  const go = async (x, y, name, ms = 900) => { await tap(x, y); await wait(ms); await shot(`gems-${part}-${name}`); };
  await save({
    rank: 10, gold: 310, supplies: 13, scrap: 10, raw: {ritual: part === 'poor' ? 1 : 4}, gems: {ritual: 1}, bought: ['ritual'], told: ['thieves', 'nets'],
    skills: ['basic_jab', 'basic_blade', 'basic_heavy', 'basic_guard', 'basic_kick'], sockets: {old_sword: 'ritual'}, heard: ['tides', 'hooks', 'village'],
    seen, challenges: bosses.map(i => i + '/boss'), finished: ['green', 'dusk'],
  });
  for (let i = 0; i < 6; i++) { await tap(579, 30); await wait(500); } // skip what is told late
  await shot(`gems-${part}-town`);
  await go(320, 424, 'village');
  await go(540, 200, 'smith');
  await go(544, 442, 'list');
  await go(544, 430, 'set', 2800);
  await go(36, 36, 'after');
  await go(36, 36, 'village3');
  await go(36, 36, 'town2');
  await go(64, 424, 'equipment');
  await go(244, 100, 'equipment2');
};
