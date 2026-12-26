// Plays the web build in a headless browser and takes pictures.
//
//   web/build.sh && node art/shots/shoot.js dist/web /tmp/shots art/shots/areas.js
//
// A flow gets {shot, tap, wait, page, save}. Taps are in the 640x480 of the game.
const fs = require('fs'), http = require('http'), path = require('path');
let playwright;
try { playwright = require('playwright'); } catch { playwright = require('/opt/npm-tools/node_modules/playwright'); }

const [root, out, flow] = process.argv.slice(2);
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
  const chrome = '/usr/bin/google-chrome';
  const browser = await playwright.chromium.launch({
    executablePath: fs.existsSync(chrome) ? chrome : undefined,
    args: ['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'],
  });
  const page = await browser.newPage({viewport: {width: 640, height: 480}});
  page.on('pageerror', e => console.log('ERROR', e.message));
  page.on('console', m => /error|panic/i.test(m.text()) && console.log(m.text()));
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  const wait = ms => page.waitForTimeout(ms);
  await wait(3500);
  await page.mouse.click(320, 240); // past the title
  await wait(700);
  await page.mouse.click(320, 160); // easy
  await wait(500);
  await require(path.resolve(flow))({
    page, wait,
    shot: name => page.screenshot({path: `${out}/${name}.png`}),
    tap: (x, y) => page.mouse.click(x, y),
    save: async profile => { // starts over with this saved game
      await page.evaluate(v => localStorage.setItem('oneagainst.save', v), JSON.stringify({difficulty: 'easy', ...profile}));
      await page.reload();
      await wait(3500);
      await page.mouse.click(320, 240);
      await wait(300);
    },
  });
  await browser.close();
  server.close();
});
