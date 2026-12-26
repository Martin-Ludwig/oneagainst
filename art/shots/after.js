// The pictures after the end of every act, as whoever knows the acts already gets them. ONLY=bidder,flat picks some.
const acts = [['ending', 'bidder', 'bidder'], ['bowls', 'successor', 'successor'], ['basin', 'meadow', 'meadow_square'], ['verdict', 'practice', 'practice'],
  ['feast', 'unstamped', 'unstamped'], ['glass', 'letter', 'oldest_letter'], ['ironing', 'dusting', 'dusting'], ['wall', 'echo', 'echo_sleeps'],
  ['twoskies', 'stain', 'old_stain'], ['hill_home', 'chuckle', 'chuckle'], ['new_laugh', 'porthole', 'porthole'], ['view_home', 'time', 'plenty_of_time'],
  ['for_everybody', 'collector', 'collector'], ['at_six', 'wash', 'wash_day'], ['first_row', 'flat', 'flat']];
const only = (process.env.ONLY || '').split(',').filter(Boolean);

module.exports = async ({shot, tap, wait, save}) => {
  for (const [i, [end, , name]] of acts.entries()) {
    if (only.length && !only.includes(name)) continue;
    await save({rank: 40, seen: ['prologue/2', 'fist', 'nudge', 'whom', 'room', 'quarrel', 'evening_lake', end]});
    await wait(1300); await shot(`${String(i + 1).padStart(2, '0')}-${name}-0`);
    await tap(320, 240); await wait(2600); await shot(`${String(i + 1).padStart(2, '0')}-${name}-1`);
    await tap(320, 240); await wait(600); await shot(`${String(i + 1).padStart(2, '0')}-${name}-2`);
  }
};
