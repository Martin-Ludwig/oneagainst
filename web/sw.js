// Service worker: keeps the game on the device so it runs offline.
// build.sh fills in FILES, every file with a hash of its content, and START,
// those the game cannot start without. A file is stored under its hash, so an
// update only loads what has changed.
//
// An update is ready as soon as START is there. The other files, a thousand
// pictures, are stored when the game asks for them and once it runs (stock).
// The update then waits until the page takes it over, see index.html.
const CACHE = 'oneagainst-game';
const OLD = 'oneagainst-files'; // until 0.80: its pages cannot take over an update
const FILES = __FILES__;
const START = __START__;

const HOME = new URL('./', self.location).href;
const keyOf = (name) => `${HOME}${name}?${FILES[name]}`;
const stored = (name) => caches.match(keyOf(name)); // in the old cache as well

async function hashOf(response) {
  const digest = await crypto.subtle.digest('SHA-256', await response.arrayBuffer());
  return [...new Uint8Array(digest)].map((b) => b.toString(16).padStart(2, '0')).join('').slice(0, 16);
}

// load gets a file and stores it if it is the one of this build. While a release
// is published the server may have another one, or an old copy: the second try
// goes around every copy.
async function load(name) {
  let response;
  for (const [url, cache] of [[name, 'no-cache'], [keyOf(name), 'no-store']]) {
    response = await fetch(url, { cache });
    if (response.ok && await hashOf(response.clone()) === FILES[name]) {
      const copy = response.clone();
      await caches.open(CACHE).then((c) => c.put(keyOf(name), copy)).catch(() => {}); // the disk may be full
      return { response, right: true };
    }
  }
  return { response, right: false };
}

// each works on the names, a few at a time.
async function each(names, work) {
  const rest = [...names];
  await Promise.all(Array.from({ length: 6 }, async () => {
    while (rest.length) await work(rest.shift());
  }));
}

async function install() {
  await each(START, async (name) => {
    if (!await stored(name) && !(await load(name)).right) throw new Error(`${name} is not the one of this build`);
  });
  if (await caches.has(OLD)) await self.skipWaiting();
}

async function activate() {
  const old = await caches.has(OLD);
  const cache = await caches.open(CACHE);
  const keep = new Set(Object.keys(FILES).map(keyOf));
  for (const request of await cache.keys()) {
    if (!keep.has(request.url)) await cache.delete(request);
  }
  if (old) {
    const before = await caches.open(OLD);
    for (const request of await before.keys()) {
      if (keep.has(request.url)) await cache.put(request, await before.match(request));
    }
  }
  for (const name of await caches.keys()) {
    if (name.startsWith('oneagainst-') && name !== CACHE) await caches.delete(name);
  }
  await self.clients.claim();
  if (old) { // nobody waits for this: the pages load only after activate has ended
    for (const page of await self.clients.matchAll({ type: 'window' })) page.navigate(page.url).catch(() => {});
  }
}

// stock stores what is still missing. What fails has another chance next time.
let stocking;
const stock = () => stocking ??= each(Object.keys(FILES), async (name) => {
  if (!await stored(name)) await load(name).catch(() => {});
}).finally(() => { stocking = undefined; });

async function answer(request) {
  const url = new URL(request.url);
  const name = (url.origin + url.pathname).slice(HOME.length) || 'index.html';
  if (request.method !== 'GET' || !url.href.startsWith(HOME) || !Object.hasOwn(FILES, name)) return fetch(request);
  return await stored(name) || (await load(name)).response;
}

self.addEventListener('install', (event) => event.waitUntil(install()));
self.addEventListener('activate', (event) => event.waitUntil(activate()));
self.addEventListener('fetch', (event) => event.respondWith(answer(event.request)));
self.addEventListener('message', (event) => {
  if (event.data === 'stock') event.waitUntil(stock());
  if (event.data === 'take over') event.waitUntil(self.skipWaiting());
});
