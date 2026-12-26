// Tau and Riva among themselves. HOME picks a part, several of them can run at once:
// greet (before a run), averse, arm, late (what was added to old saved games), night (a day ends), map.
const story = ['prologue/2', 'fist', 'visit', 'shadow', 'magpie', 'ending', 'mask', 'duo', 'nudge', 'dusk', 'mayor', 'whom', 'six', 'aria', 'tucked', 'steps', 'bunks', 'lullaby', 'room', 'bowls'];
const low = [...story, 'low', 'bench'];
const bosses = ['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn', 'shadow', 'illusion', 'mesmer', 'hush'];
const skills = ['basic_jab', 'basic_blade', 'basic_heavy', 'basic_guard', 'basic_kick'];

module.exports = async ({shot, tap, wait, save, page}) => {
  const part = process.env.HOME_PART || 'greet';
  let n = 0;
  const see = () => shot(`home-${part}-${String(n++).padStart(2, '0')}`);
  const profile = more => save({rank: 24, gold: 900, supplies: 40, host: {}, met: [], heard: ['tides'], skills, challenges: bosses.map(i => i + '/boss'), ...more});
  if (part === 'late') {
    await profile({seen: ['prologue/2', 'visit', 'shadow', 'magpie', 'ending', 'mask', 'duo', 'dusk', 'mayor', 'six', 'aria', 'tucked', 'steps', 'bunks', 'lullaby', 'bowls', 'low', 'bench', 'deep', 'chairs', 'bath', 'basin']});
    for (let i = 0; i < 8; i++) { await see(); await wait(700); await tap(320, 300); await wait(300); }
  } else if (part === 'map') {
    await profile({rank: 3, challenges: ['basic/boss'], seen: ['prologue/2', 'fist'], day: {trips: 1}});
    await tap(460, 324); await wait(1200); await see();
  } else if (part === 'night') { // nobody defends himself, and the third trip ends the day
    await profile({rank: 1, challenges: [], seen: ['prologue/2', 'fist'], day: {trips: 2}});
    await tap(460, 324); await wait(900);
    await tap(546, 436); await wait(700);
    await tap(530, 430); await wait(1300); await tap(320, 200); // what the boss says
    for (let i = 0; i < 70; i++) await wait(1000);
    await see(); await tap(320, 430);
    for (let i = 0; i < 3; i++) { await wait(900); await see(); await tap(320, 300); }
  } else {
    await profile({seen: {greet: story, averse: [...low, 'quarrel', 'deep'], arm: low}[part]});
    await tap(460, 324); await wait(900);
    await tap(...(part === 'greet' ? [408, 187] : [300, 146])); await wait(700);
    await tap(546, 436); await wait(700); await see();
    await tap(530, 430);
    for (let i = 0; i < 12; i++) await see();
  }
};
