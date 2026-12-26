// The star chart: before a flight, with a rank that is missing, later, the flight, the next page and the keys.
const first = ['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn'], second = ['shadow', 'illusion', 'mesmer', 'hush'], third = ['forest', 'earth', 'frost', 'storm', 'bath'];
const seen = ['prologue/2', 'visit', 'shadow', 'magpie', 'ending', 'mask', 'duo'];
module.exports = async ({shot, tap, wait, save, page}) => {
  const key = async (...names) => { for (const n of names) { await page.keyboard.press(n); await wait(1100); } };
  const game = (bosses, more) => save({rank: 6, gold: 1234, supplies: 20, seen, challenges: bosses.map(i => i + "/boss"), ...more});
  const chart = async () => { await tap(460, 324); await wait(900); await tap(150, 30); };
  await game(first);
  await chart(); await wait(450); await shot('chart-flight'); await wait(1200); await shot('chart-ready');
  await game(first, {rank: 5, ranked: true});
  await chart(); await wait(1500); await shot('chart-rank');
  await game([...first, 'shadow', 'illusion'], {rank: 8, seen: [...seen, 'dusk']});
  await chart(); await wait(1500); await shot('chart-second');
  await tap(540, 246); await wait(500); await shot('chart-dark');
  await key('r'); await shot('chart-far');
  await key('r', 'ArrowLeft'); await shot('chart-keys');
  await key('ArrowDown'); await shot('chart-keys-bar');
  await game([...first, ...second, ...third], {rank: 12, seen: [...seen, 'dusk', 'low', ...(process.env.LATER || '').split(',')]});
  await chart(); await wait(1500); await shot('chart-third');
  if (process.env.LATER) { await tap(92, 262); await wait(1300); await shot('chart-later'); await tap(370, 164); await wait(1300); await shot('chart-away'); }
};
