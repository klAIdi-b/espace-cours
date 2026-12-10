"""Application installable (Carnet vif, étape 10, 09.12.2026).

Appelé par construire.py, pour la version GitHub seulement (l'artefact claude.ai n'est pas touché).
Produit dans docs/ : manifest.webmanifest, icones/*.png (dessinées ici avec Pillow), hors-connexion.html et sw.js.

Règles
- Réseau d'abord pour toutes les pages : avec du réseau, l'élève reçoit toujours la version en ligne.
  La copie gardée sur l'appareil ne sert que sans réseau.
- La version du service worker est une empreinte de tout docs/ : chaque publication qui change quelque chose
  change sw.js, que le navigateur revérifie à chaque visite (updateViaCache « none »).
- Interrupteur d'arrêt : "application": false dans outils/config.json publie un sw.js qui efface ses copies
  et se désinstalle. Ne jamais supprimer docs/sw.js à la main.
- Aucun envoi, aucune statistique. Le service worker ne lit ni n'écrit localStorage.
"""
import hashlib, json, re
from pathlib import Path

PAPIER, VIOLET, BLANC = (245, 242, 236), (107, 78, 255), (255, 255, 255)
# Identité Geist, étape 6 (10.12.2026) : icône de l'application, l'étiquette violette penchée et le « e » blanc du logo
# (lettre « e » de Geist, graisse 800, en unités de police ; dessinée ici sans police installée)
LETTRE_E = ("M314 -12Q230 -12 167 23Q104 58 69 121Q34 184 34 269Q34 354 69 417Q104 479 166 515Q229 550 313 550"
            "Q397 550 458 514Q520 479 553 413Q586 347 586 256V224H212Q215 168 243 140Q272 113 317 113Q351 113 374 126"
            "Q397 140 407 171L579 161Q557 77 486 33Q415 -12 314 -12ZM212 322H412Q410 375 383 402Q356 428 313 428"
            "Q272 428 244 400Q217 372 212 322Z")


def _contours(chemin):
    """Contours du chemin (commandes M, L, H, V, Q, Z), courbes découpées en petits segments."""
    l, cour, x, y = [], [], 0.0, 0.0
    for cmd, args in re.findall(r"([MLHVQZ])([^MLHVQZ]*)", chemin):
        v = [float(a) for a in re.findall(r"-?[\d.]+", args)]
        if cmd == "M": cour = [(v[0], v[1])]; x, y = v
        elif cmd == "L": x, y = v; cour.append((x, y))
        elif cmd == "H": x = v[0]; cour.append((x, y))
        elif cmd == "V": y = v[0]; cour.append((x, y))
        elif cmd == "Q":
            for k in range(0, len(v), 4):
                cx, cy, ex, ey = v[k:k + 4]
                for n in range(1, 13):
                    s = n / 12
                    cour.append(((1 - s) ** 2 * x + 2 * (1 - s) * s * cx + s * s * ex, (1 - s) ** 2 * y + 2 * (1 - s) * s * cy + s * s * ey))
                x, y = ex, ey
        elif cmd == "Z": l.append(cour); cour = []
    return l


def _carnet(taille, part, fond=PAPIER):
    """L'étiquette violette penchée du logo (viewBox 48), centrée, occupant la part donnée du carré."""
    from PIL import Image, ImageDraw
    k = 4  # dessin agrandi puis réduit, pour des bords lisses
    S = taille * k
    calque = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(calque)
    u = S * part / 38.0          # l'étiquette fait 38 x 38 unités
    ox, oy = S / 2 - 24 * u, S / 2 - 24 * u
    P = lambda x, y: (ox + x * u, oy + y * u)
    d.rounded_rectangle([P(5, 5), P(43, 43)], radius=9 * u, fill=VIOLET)
    # translate(24 24.5) scale(.05 -.05) translate(-310 -269)
    E = lambda gx, gy: P(24 + .05 * (gx - 310), 24.5 - .05 * (gy - 269))
    ext, oeil = _contours(LETTRE_E)
    d.polygon([E(*q) for q in ext], fill=BLANC)
    d.polygon([E(*q) for q in oeil], fill=VIOLET)
    calque = calque.rotate(3, resample=Image.BICUBIC, center=(S / 2, S / 2))
    im = Image.new("RGB", (S, S), fond)
    im.paste(calque, (0, 0), calque)
    return im.resize((taille, taille), Image.LANCZOS)


def icones(dossier):
    dossier.mkdir(parents=True, exist_ok=True)
    _carnet(192, .72).save(dossier / "icone-192.png", optimize=True)
    _carnet(512, .72).save(dossier / "icone-512.png", optimize=True)
    _carnet(512, .56).save(dossier / "icone-maskable-512.png", optimize=True)   # dans le cercle de sécurité d'Android
    _carnet(180, .70).save(dossier / "apple-touch-icon.png", optimize=True)


MANIFESTE = {
    "id": "./", "name": "Espace cours", "short_name": "Espace cours", "lang": "fr", "dir": "ltr",
    "description": "Cours, exercices et révisions, sur votre appareil.",
    "start_url": "./", "scope": "./", "display": "standalone", "orientation": "any",
    "background_color": "#F5F2EC", "theme_color": "#F5F2EC",
    "icons": [
        {"src": "icones/icone-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "icones/icone-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "icones/icone-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}

# Dans le <head> du portail
TETE_PORTAIL = """<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icones/apple-touch-icon.png">
<meta name="apple-mobile-web-app-title" content="Espace cours">
<meta name="mobile-web-app-capable" content="yes">
<script id="ec-appli">
/* Application installable (09.12.2026) : service worker de /espace-cours/, aucune donnée envoyée */
window.EC_APPLI = true; window.EC_VERSION = "__VERSION__";
addEventListener("beforeinstallprompt", function(e){ e.preventDefault(); window.EC_INSTALL = e; try { document.dispatchEvent(new Event("ec-install")); } catch(x){} });
if ("serviceWorker" in navigator) addEventListener("load", function(){ navigator.serviceWorker.register("sw.js", {scope:"./", updateViaCache:"none"}).catch(function(){}); });
</script>
"""

# Dans chaque ressource (après la barre « ← Espace cours ») : enregistrement seulement
SCRIPT_RESSOURCE = """<script id="ec-appli">if ("serviceWorker" in navigator) addEventListener("load", function(){ navigator.serviceWorker.register("../sw.js", {scope:"../", updateViaCache:"none"}).catch(function(){}); });</script>
"""

HORS_CONNEXION = r"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Pas encore sur cet appareil · Espace cours</title><meta name="robots" content="noindex">
<style>
@font-face{font-family:"Geist";src:url("polices/geist-variable.woff2") format("woff2");font-weight:100 900;font-display:swap}
:root{--fond:#F5F2EC;--surface:#FFFFFF;--surface-2:#EAE5DC;--encre:#111014;--doux:#5E5966;--trait:#DDD7CC;--ok:#0F7A57;--ok-pale:#DDF5E6;--action:#111014;--sur-action:#FFFFFF;--focus:#111014;color-scheme:light}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--fond:#121016;--surface:#1C1A22;--surface-2:#26232D;--encre:#F3F0EA;--doux:#ADA8B8;--trait:#34303C;--ok:#5FE3B2;--ok-pale:#173A27;--action:#F3F0EA;--sur-action:#121016;--focus:#F3F0EA;color-scheme:dark}}
:root[data-theme="dark"]{--fond:#121016;--surface:#1C1A22;--surface-2:#26232D;--encre:#F3F0EA;--doux:#ADA8B8;--trait:#34303C;--ok:#5FE3B2;--ok-pale:#173A27;--action:#F3F0EA;--sur-action:#121016;--focus:#F3F0EA;color-scheme:dark}
*{box-sizing:border-box}body{margin:0;background:var(--fond);color:var(--encre);font:17px/1.55 "Geist",system-ui,sans-serif}
main{max-width:600px;margin:0 auto;padding:24px 16px 48px}h1,h2{font-family:"Geist",system-ui,sans-serif;font-weight:700;letter-spacing:-.03em;line-height:1.1}
h1{font-size:28px;margin:12px 0 8px}h2{font-size:20px;margin:28px 0 10px}p{max-width:70ch;margin:0 0 12px}
.ico{width:72px;height:72px;border-radius:20px;background:var(--surface-2);display:grid;place-items:center}
.ico svg{width:36px;height:36px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
ul{list-style:none;margin:0;padding:0;display:grid;gap:10px}
li a{display:flex;flex-direction:column;gap:4px;padding:14px;border-radius:16px;border:1.5px solid var(--trait);background:var(--surface);color:var(--encre);text-decoration:none;font-weight:700;min-height:48px}
.pastille{align-self:flex-start;font-size:14px;font-weight:700;padding:1px 9px;border-radius:999px;background:var(--ok-pale);color:var(--ok);border:1px solid var(--ok)}
.btn{display:inline-flex;align-items:center;min-height:48px;padding:0 20px;border-radius:999px;background:var(--action);color:var(--sur-action);font-weight:700;text-decoration:none;margin-top:20px}
a:focus-visible{outline:3px solid var(--focus);outline-offset:3px}
.doux{color:var(--doux)}
</style>
<script>try{var t=JSON.parse(localStorage.getItem("espace-cours-theme-v1"));if(t==="dark"||t==="light")document.documentElement.setAttribute("data-theme",t);}catch(e){}</script>
</head><body><main>
<span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M7 18h10a4 4 0 0 0 .5-8A6 6 0 0 0 6 9.5 4.3 4.3 0 0 0 7 18z"/><path d="M4 4l16 16"/></svg></span>
<h1>Pas encore sur cet appareil</h1>
<p>Vous êtes hors connexion et cette ressource n'a jamais été ouverte ici. Ouvrez-la une fois avec du réseau : elle restera ensuite disponible, même sans connexion.</p>
<h2 id="dispo-t">Disponibles maintenant</h2>
<ul id="dispo" aria-labelledby="dispo-t"><li class="doux">Recherche des ressources gardées…</li></ul>
<a class="btn" href="./">← Retour à l'accueil</a>
</main>
<script>
(function(){
  var ul = document.getElementById("dispo");
  function vide(){ ul.innerHTML = '<li class="doux">Aucune ressource n\'est encore gardée sur cet appareil.</li>'; }
  if (!("caches" in window)) return vide();
  caches.open("ec-ressources").then(function(c){ return c.keys().then(function(ks){
    return Promise.all(ks.map(function(k){ return c.match(k).then(function(r){ return r ? r.text() : ""; }).then(function(t){ var m = /<title>([^<]*)<\/title>/i.exec(t); return {url:k.url, titre:m ? m[1].trim() : k.url.split("/").pop()}; }); }));
  }); }).then(function(l){
    if (!l.length) return vide();
    ul.textContent = "";
    l.sort(function(a, b){ return a.titre.localeCompare(b.titre, "fr"); }).forEach(function(x){
      var li = document.createElement("li"), a = document.createElement("a"), b = document.createElement("span"), s = document.createElement("span");
      a.href = x.url; b.textContent = x.titre; s.className = "pastille"; s.textContent = "Hors connexion";
      a.appendChild(b); a.appendChild(s); li.appendChild(a); ul.appendChild(li);
    });
  }).catch(vide);
})();
</script>
</body></html>
"""

SW = r"""/* Espace cours, service worker (Carnet vif, étape 10, 09.12.2026). Fichier produit par outils/construire.py.
   Réseau d'abord : avec du réseau, toujours la version en ligne. Sans réseau, la dernière copie gardée.
   Rien n'est envoyé nulle part. localStorage n'est ni lu ni modifié. */
const VERSION = "__VERSION__";
const COQUE = "ec-coque-" + VERSION, RESS = "ec-ressources";
const BASE = new URL("./", self.location).pathname;
const A_GARDER = ["./", "hors-connexion.html", "manifest.webmanifest", __FICHIERS__];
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
"""

SW_ARRET = r"""/* Espace cours : application désactivée (interrupteur "application": false dans outils/config.json).
   Ce service worker efface ses copies, se désinstalle et recharge les pages ouvertes. */
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", e => {
  e.waitUntil((async () => {
    for (const k of await caches.keys()) if (k.startsWith("ec-")) await caches.delete(k);
    await self.registration.unregister();
    for (const c of await self.clients.matchAll({type: "window"})) c.navigate(c.url);
  })());
});
"""


def version(racine):
    """Empreinte de tout ce qui fait le site (contenu, pages, outils, réglages) : change à chaque publication qui change quelque chose."""
    h = hashlib.sha256(SW.encode())
    for d in ("src", "outils"):
        for p in sorted((racine / d).rglob("*")):
            if p.is_file() and "__pycache__" not in p.parts:
                h.update(p.relative_to(racine).as_posix().encode()); h.update(p.read_bytes())
    return "v-" + h.hexdigest()[:12]


def construire(docs, actif, v):
    """À appeler quand tout docs/ est écrit. Renvoie la version, ou None si l'interrupteur est sur false."""
    if not actif:
        for n in ("manifest.webmanifest", "hors-connexion.html"):
            if (docs / n).exists(): (docs / n).unlink()
        (docs / "sw.js").write_text(SW_ARRET, encoding="utf8")
        return None
    icones(docs / "icones")
    (docs / "manifest.webmanifest").write_text(json.dumps(MANIFESTE, ensure_ascii=False, indent=1), encoding="utf8")
    (docs / "hors-connexion.html").write_text(HORS_CONNEXION, encoding="utf8")
    fichiers = sorted(p.relative_to(docs).as_posix() for d in ("polices", "icones") for p in (docs / d).glob("*") if p.suffix in (".woff2", ".png"))
    (docs / "sw.js").write_text(SW.replace("__VERSION__", v).replace("__FICHIERS__", ", ".join(json.dumps(f) for f in fichiers)), encoding="utf8")
    return v
