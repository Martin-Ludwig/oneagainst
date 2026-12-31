// Takes a picture of everything in an act, without playing there. Needs a build with the tag probe:
//   PROBE=1 web/build.sh && ACT=evenfield node art/shots/shoot.js dist/web /tmp/shots art/shots/probe.js
// tools/act.py does that and makes sheets of the pictures. ACT is the new world or the area of an act that leads back. ONLY picks shots by a part
// of their name, SHARD=0/4 takes every fourth.
module.exports = async ({page, wait, shot}) => {
  const all = (await page.evaluate(id => window.shots(id), process.env.ACT)).split(' ').filter(n => n.includes(process.env.ONLY || ''));
  const [mine, shards] = (process.env.SHARD || '0/1').split('/').map(Number);
  await page.evaluate(() => { localStorage.setItem('oneagainst.save', '{}'); });
  await page.waitForFunction(() => window.stocked, null, {timeout: 90000}); // or the first pictures show the meadow that stands in
  for (const [i, name] of all.entries()) {
    if (i % shards !== mine) continue;
    await page.evaluate(n => window.shoot(n), name);
    await wait(/^scene|^words|^hails|^atonce/.test(name) ? 2600 : /^map|^chart|^over/.test(name) ? 1500 : 1100);
    await shot(String(i).padStart(3, '0') + '_' + name.replace(/\//g, '_'));
    console.log(name);
  }
};
