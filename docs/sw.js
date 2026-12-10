/* Espace cours, service worker (Carnet vif, étape 10, 09.12.2026). Fichier produit par outils/construire.py.
   Réseau d'abord : avec du réseau, toujours la version en ligne. Sans réseau, la dernière copie gardée.
   Rien n'est envoyé nulle part. localStorage n'est ni lu ni modifié. */
const VERSION = "v-e065c5f1f025";
const COQUE = "ec-coque-" + VERSION, RESS = "ec-ressources";
const BASE = new URL("./", self.location).pathname;
const A_GARDER = ["./", "hors-connexion.html", "manifest.webmanifest", "icones/apple-touch-icon.png", "icones/icone-192.png", "icones/icone-512.png", "icones/icone-maskable-512.png", "polices/atkinson-hyperlegible-next-latin.woff2", "polices/bricolage-grotesque-latin.woff2", "polices/geist-variable.woff2", "polices/material-symbols-rounded-quiz.woff2"];
const DELAI = 4000;

self.addEventListener("install", e => {
  e.waitUntil(caches.open(COQUE).then(c => c.addAll(A_GARDER.map(u => new Request(u, {cache: "reload"})))).then(() => self.skipWaiting()));
});

self.addEventListener("activate", e => {
  e.waitUntil((async () => {
    for (const k of await caches.keys()) if (k.startsWith("ec-coque-") && k !== COQUE) await caches.delete(k);
    await self.clients.claim();
    for (const c of await self.clients.matchAll({type: "window"})) c.postMessage({type: "ec-version", v: VERSION});
  })());
});

function cle(url){ const u = new URL(url); let p = u.pathname; if (p.endsWith("/index.html")) p = p.slice(0, -10); return u.origin + p; }

async function page(req){
  const url = new URL(req.url), estRess = url.pathname.startsWith(BASE + "ressources/");
  const cache = await caches.open(estRess ? RESS : COQUE);
  const reseau = fetch(req).then(async r => {
    if (r && r.ok && r.type === "basic") await cache.put(cle(req.url), r.clone());
    return r;
  });
  const r = await Promise.race([reseau.catch(() => null), new Promise(ok => setTimeout(() => ok(null), DELAI))]);
  if (r) return r;
  {
    const copie = await cache.match(cle(req.url));
    if (copie){
      /* Copie servie faute de réseau rapide : si la version en ligne arrive ensuite et diffère, on le dit à la page */
      reseau.then(async r => { if (r && r.ok){ const a = await copie.clone().text(), b = await r.clone().text(); if (a !== b) for (const c of await self.clients.matchAll({type: "window"})) c.postMessage({type: "ec-nouvelle-version"}); } }).catch(() => {});
      return copie;
    }
    const tard = await reseau.catch(() => null); if (tard) return tard;
    if (estRess){  /* page d'information, avec une base pour que ses liens et polices pointent vers le site */
      const hc = await caches.match(new URL("hors-connexion.html", self.location).href);
      if (hc) return new Response((await hc.text()).replace("<head>", '<head><base href="' + new URL("./", self.location).href + '">'), {headers: {"Content-Type": "text/html; charset=utf-8"}});
    }
    return (await caches.match(new URL("./", self.location).href)) || Response.error();
  }
}

self.addEventListener("fetch", e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== "GET" || url.origin !== location.origin || !url.pathname.startsWith(BASE)) return;
  if (req.mode === "navigate" || req.destination === "document" || req.destination === "iframe"){ e.respondWith(page(req)); return; }
  e.respondWith(caches.match(req, {ignoreSearch: true}).then(c => c || fetch(req)));
});
