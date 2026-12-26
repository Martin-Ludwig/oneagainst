// Plays the same fight every time and keeps a few pictures of it: the page gets
// its own clock and its own dice.   node art/shots/film.js <build> <out> <area>
const fs = require('fs'), http = require('http'), path = require('path');
let playwright;
try { playwright = require('playwright'); } catch { playwright = require('/opt/npm-tools/node_modules/playwright'); }

const [root, out, area] = process.argv.slice(2);
const bosses = ['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon'].map(id => id + '/boss');
let more = {};
if (area == 6) more = {seen: ['visit', 'shadow', 'magpie'], challenges: bosses};
if (area > 6) more = {seen: ['visit', 'shadow', 'magpie', 'ending', 'mask', 'duo', 'dusk'], challenges: [...bosses, 'dawn/boss'], stops: ['eventide']};
if (area == 8) more = {...more, challenges: [...more.challenges, 'shadow/boss'], told: ['thieves']};
if (area == 9) more = {...more, seen: [...more.seen, 'parked', 'tucked', 'steps'], challenges: [...more.challenges, 'shadow/boss', 'illusion/boss'], told: ['thieves', 'laughter']};
if (area > 6) more.seen.push('mayor', 'six', 'aria', 'nudge', 'whom');
more.seen = [...(more.seen || []), 'prologue/2', 'fist'];
if (area == 10) more = {...more, seen: [...more.seen, 'parked', 'tucked', 'steps', 'bunks', 'lullaby'], challenges: [...more.challenges, 'shadow/boss', 'illusion/boss', 'mesmer/boss'], told: ['thieves', 'laughter', 'slippers']};
const types = {'.html': 'text/html', '.js': 'text/javascript', '.wasm': 'application/wasm', '.png': 'image/png'};
const shots = [10, 60, 130, 175, 240, 285];
const taps = {20: [70, 400], 62: [205, 400], 104: [70, 400], 146: [430, 400], 190: [70, 400], 230: [570, 400], 262: [70, 400]};

const server = http.createServer((request, response) => {
  const file = path.join(root, request.url === '/' ? 'index.html' : request.url.split('?')[0]);
  fs.readFile(file, (error, data) => {
    if (error) { response.writeHead(404); return response.end(); }
    response.writeHead(200, {'content-type': types[path.extname(file)] || 'application/octet-stream'});
    response.end(data);
  });
});

server.listen(0, async () => {
  fs.mkdirSync(out, {recursive: true});
  const browser = await playwright.chromium.launch({args: ['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']});
  const page = await browser.newPage({viewport: {width: 640, height: 480}});
  page.on('pageerror', e => console.log('ERROR', e.message));
  await page.addInitScript(roof => {
    localStorage.setItem('oneagainst.save', JSON.stringify({rank: 20, gold: 99, supplies: 200, ...roof}));
    let seed = 12345, now = 1000, queue = [], gl;
    crypto.getRandomValues = a => {
      const bytes = new Uint8Array(a.buffer, a.byteOffset, a.byteLength);
      for (let i = 0; i < bytes.length; i++) bytes[i] = (seed = (seed * 1103515245 + 12345) & 0x7fffffff) >> 16;
      return a;
    };
    performance.now = () => now;
    Date.now = () => 1.7e12 + now;
    window.requestAnimationFrame = f => queue.push(f);
    const getContext = HTMLCanvasElement.prototype.getContext;
    HTMLCanvasElement.prototype.getContext = function (...a) {
      const context = getContext.apply(this, a);
      if (context && /webgl/.test(a[0])) gl = context;
      return context;
    };
    window.step = keep => {
      now += 1000 / 30;
      const due = queue;
      queue = [];
      for (const f of due) f(now);
      return keep && gl ? gl.canvas.toDataURL('image/png') : null;
    };
  }, more);
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  const run = async n => { for (let i = 0; i < n; i++) await page.evaluate(() => step()); };
  const tap = async (x, y) => {
    await page.mouse.move(x, y); await run(1);
    await page.mouse.down(); await run(2);
    await page.mouse.up(); await run(20);
  };
  for (let i = 0; i < 40; i++) { await page.waitForTimeout(50); await run(1); }
  await tap(320, 240); // past the title
  await tap(460, 324); // explore
  await tap(...(area > 6 ? [204, 306] : [284, 322])); // a town, because a chosen spot opens when it is tapped again
  await tap(...[[168, 338], [440, 334], [306, 222], [336, 108], [556, 200], [466, 190], [556, 106], [362, 214], [170, 150], [446, 128], [524, 196]][area]);
  await tap(546, 436); // go
  await page.waitForTimeout(800);
  await tap(530, 430); // start
  for (let i = 0; i <= shots.at(-1); i++) {
    if (taps[i]) { await page.mouse.move(...taps[i]); await page.mouse.down(); }
    if (taps[i - 3]) await page.mouse.up();
    const picture = await page.evaluate(keep => step(keep), shots.includes(i));
    if (picture) fs.writeFileSync(`${out}/${String(i).padStart(3, '0')}.png`, Buffer.from(picture.split(',')[1], 'base64'));
  }
  await browser.close();
  server.close();
});
