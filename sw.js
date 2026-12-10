/* Service worker e-shopu VŠTE – rychlé opakované načtení.
   - fotky, písma, 3D modely a knihovny: hned z mezipaměti, na pozadí se zkontroluje novější verze
   - stránky, styly a skripty: vždy ze sítě (aktuální verze), mezipaměť jen když síť nejde nebo je moc pomalá
   - videa otáčení (.mp4) se neukládají (prohlížeč je stahuje po kouscích)
   Po větší změně stačí zvýšit VERZE – stará mezipaměť se smaže. */
const VERZE = "v18";
const CACHE = "vste-eshop-" + VERZE;
const ZDE = new URL("./", self.location).pathname;
const MEDIA = /\.(?:webp|jpe?g|png|svg|gif|woff2|glb)$/i;

self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", e => e.waitUntil(
  caches.keys().then(k => Promise.all(k.filter(x => x.startsWith("vste-eshop-") && x !== CACHE).map(x => caches.delete(x))))
    .then(() => self.clients.claim())));

const uloz = (c, req, res) => { if (res.ok && res.type === "basic") c.put(req, res.clone()).catch(() => {}); return res; };

self.addEventListener("fetch", e => {
  const req = e.request, u = new URL(req.url);
  if (req.method !== "GET" || u.origin !== self.location.origin || !u.pathname.startsWith(ZDE)
      || req.headers.has("range") || /\.mp4$/i.test(u.pathname) || u.pathname.endsWith("/sw.js")) return;

  if (MEDIA.test(u.pathname) || u.pathname.includes("/js/vendor/")) {
    /* rychle z mezipaměti, na pozadí obnovit */
    e.respondWith(caches.open(CACHE).then(async c => {
      const hit = await c.match(req);
      const sit = fetch(req).then(res => uloz(c, req, res));
      if (hit) { e.waitUntil(sit.catch(() => {})); return hit; }
      return sit;
    }));
    return;
  }

  /* stránky, CSS, JS: síť (nejvýš 4 s), jinak poslední uložená verze */
  e.respondWith(caches.open(CACHE).then(async c => {
    const sit = fetch(req).then(res => uloz(c, req, res));
    const zaloha = new Promise(r => setTimeout(r, 4000)).then(() => c.match(req)).then(h => h || sit);
    try { return await Promise.race([sit, zaloha]); }
    catch { return (await c.match(req)) || (await c.match(req, { ignoreSearch: true })) || Response.error(); }
  }));
});
