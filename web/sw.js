// Service worker: stores the whole game on first visit so it runs offline.
// build.sh fills in FILES, every file with a hash of its content. A file is
// stored under its hash, so an update only loads what has changed.
const CACHE = 'oneagainst-files';
const FILES = __FILES__;

const HOME = new URL('./', self.location).href;
const keyOf = (name) => `${HOME}${name}?${FILES[name]}`;

async function hashOf(response) {
  const digest = await crypto.subtle.digest('SHA-256', await response.arrayBuffer());
  return [...new Uint8Array(digest)].map((b) => b.toString(16).padStart(2, '0')).join('').slice(0, 16);
}

// One file after the other, so the running game comes first. If the visit ends
// early, the next one goes on where this one stopped.
async function install() {
  const cache = await caches.open(CACHE);
  for (const name of Object.keys(FILES)) {
    if (await cache.match(keyOf(name))) continue;
    const response = await fetch(name, { cache: 'no-cache' }); // the browser may still have it
    if (!response.ok || await hashOf(response.clone()) !== FILES[name]) throw new Error(`${name} is not the one of this build`);
    await cache.put(keyOf(name), response);
  }
  await self.skipWaiting();
}

async function activate() {
  for (const name of await caches.keys()) {
    if (name.startsWith('oneagainst-') && name !== CACHE) await caches.delete(name);
  }
  const cache = await caches.open(CACHE);
  const keep = new Set(Object.keys(FILES).map(keyOf));
  for (const request of await cache.keys()) {
    if (!keep.has(request.url)) await cache.delete(request);
  }
  await self.clients.claim();
}

async function answer(request) {
  const url = new URL(request.url);
  const name = (url.origin + url.pathname).slice(HOME.length) || 'index.html';
  const hit = url.href.startsWith(HOME) && FILES[name] && await (await caches.open(CACHE)).match(keyOf(name));
  return hit || fetch(request);
}

self.addEventListener('install', (event) => event.waitUntil(install()));
self.addEventListener('activate', (event) => event.waitUntil(activate()));
self.addEventListener('fetch', (event) => event.respondWith(answer(event.request)));
