// Pyon · the service worker: keeps the app's own files on the device, so that Pyon opens and plays offline
// (common/app-delivery.md, 4). Online it fetches fresh copies first, so a new build shows at once; offline, or after
// 4 seconds without an answer, the copy kept. The CCN Cloud is never cached: its calls always go to the network.
// tools/build.py writes this file as sw.js with the build stamped in BUILD, so a new build replaces the old cache.
// © Computational Classnotes · CC BY-NC-SA 4.0
const BUILD = '2026.12.03-2004';
const CACHE = 'pyon-' + BUILD;
const SHELL = ['./', 'index.html', 'welcome.html', 'manga.html', 'cubes.html', 'manga-img/kk-meadow.jpg', 'manga-img/kk-mochi-hop.jpg', 'manga-img/kk-onigiri-hop.jpg', 'art/ccn-brand-stacked.png', 'manifest.webmanifest', 'icons/icon-180.png', 'icons/icon-192.png', 'icons/icon-512.png', 'icons/maskable-512.png'];
self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((k) => k.startsWith('pyon-') && k !== CACHE).map((k) => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', (e) => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || url.origin !== location.origin) return;   // the CCN Cloud: always the network, never kept
  if (!url.pathname.startsWith(new URL('./', self.registration.scope).pathname)) return;
  if (url.searchParams.has('pyon-net')) return;                              // the Update button's checks: the network only
  const kept = () => caches.match(e.request, { ignoreSearch: true });
  e.respondWith(new Promise((resolve) => {
    let done = false;
    const fallback = () => kept().then((hit) => { if (!done && hit) { done = true; resolve(hit); } });
    const timer = setTimeout(fallback, 4000);
    fetch(e.request, { cache: 'no-cache' }).then((res) => {
      clearTimeout(timer);
      if (res.ok) { const copy = res.clone(); caches.open(CACHE).then((c) => c.put(e.request, copy)); }
      if (!done) { done = true; resolve(res); }
    }).catch(() => { clearTimeout(timer); kept().then((hit) => { if (!done) { done = true; resolve(hit || Response.error()); } }); });
  }));
});
