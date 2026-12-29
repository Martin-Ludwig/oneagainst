// The ways from screen to screen, picture by picture: the page gets its own clock.
//   web/build.sh && node art/shots/passages.js dist/web /tmp/shots [fight]
const fs = require('fs'), http = require('http'), path = require('path');
let playwright;
try { playwright = require('playwright'); } catch { playwright = require('/opt/npm-tools/node_modules/playwright'); }

const [root, out, fight] = process.argv.slice(2);
const save = {difficulty: 'easy', rank: 6, gold: 1234, supplies: 20, seen: ['prologue/2', 'visit', 'shadow', 'magpie', 'ending', 'mask', 'duo', 'fist'],
  challenges: ['basic', 'fire', 'wild', 'ritual', 'clockwork', 'neon', 'dawn'].map(id => id + '/boss')};
const types = {'.html': 'text/html', '.js': 'text/javascript', '.wasm': 'application/wasm', '.png': 'image/png'};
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
  page.on('console', m => /error|panic/i.test(m.text()) && console.log(m.text()));
  await page.addInitScript(profile => {
    localStorage.setItem('oneagainst.save', JSON.stringify(profile));
    let now = 1000, queue = [], gl;
    performance.now = () => now;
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
  }, save);
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  const run = async n => { for (let i = 0; i < n; i++) await page.evaluate(() => step()); };
  const tap = async (name, x, y, pictures = 16) => { // and what is seen after it
    await page.mouse.click(x, y);
    for (let i = 0; i < pictures; i++) {
      const picture = await page.evaluate(() => step(true));
      if (name && picture) fs.writeFileSync(`${out}/${name}-${String(i).padStart(2, '0')}.png`, Buffer.from(picture.split(',')[1], 'base64'));
    }
    await page.waitForTimeout(700); // the pictures of the next screen arrive
    await run(45);
  };
  for (let i = 0; i < 60; i++) { await page.waitForTimeout(50); await run(1); }
  await tap('title', 320, 240, 8);
  const later = async () => { for (let i = 0; i < 14; i++) { await page.mouse.click(580, 30); await run(25); } }; // what is told first
  await later();
  await tap('explore', 460, 324, 8);
  if (fight) {
    await tap('', 213, 309, 1); // the meadow
    await tap('stop', 546, 436, 8);
    await tap('fight', 530, 430, 24);
  } else {
    await tap('fly', 150, 30);
    await tap('land', 546, 436);
  }
  await browser.close();
  server.close();
});
