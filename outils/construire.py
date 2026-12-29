"""Construit les deux versions d'Espace cours à partir de src/.

    python outils/construire.py

docs/                  site GitHub Pages (portail + ressources, navigation dans le même onglet)
artefact/index.html    page à republier dans l'artefact claude.ai « Espace cours commerce »

src/portail.html             gabarit du site GitHub, libre d'évoluer
src/portail_artefact.html    gabarit de l'artefact, figé (même contenu, ancien design)

Réglage « liens_dans_artefact » de outils/config.json
  "claude"  l'artefact garde ses liens vers les artefacts claude.ai d'origine (les ressources
            nouvelles, qui n'existent que sur GitHub, pointent vers GitHub)
  "github"  toutes les ressources de l'artefact pointent vers leur page GitHub
"""
import copy, html, json, re, shutil, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import couche_ressources  # Carnet vif, étape 6 (08.12.2026)
import application  # application installable, étape 10 (09.12.2026)
import maitrise  # mode maîtrise (13.12.2026)
import qualite_questions  # contrôle de qualité des questions (14.12.2026)

RACINE = Path(__file__).resolve().parent.parent
SRC, DOCS, ARTEFACT = RACINE / "src", RACINE / "docs", RACINE / "artefact"
CONFIG = json.loads((RACINE / "outils" / "config.json").read_text(encoding="utf8"))
BASE = CONFIG["base_github"]
LOCAL = re.compile(r"^ressources/([a-z0-9-]+)\.html(#[A-Za-z0-9_-]*)?$")

CLIC_MEME_ONGLET = """<script id="github-navigation">
/* Version GitHub : les ressources du site s'ouvrent dans le même onglet, la flèche retour ramène ici */
document.addEventListener("click", function(e){
  if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
  var a = e.target && e.target.closest ? e.target.closest('a[target="_blank"]') : null;
  if (!a || a.origin !== location.origin) return;
  a.removeAttribute("target"); a.removeAttribute("rel");
}, true);
</script>
"""

# ===== Carnet vif, étape 5 (08.12.2026) : couche commune des ressources =====
# Police, thème et barre « Espace cours » identiques partout, sans toucher la logique des pages
# ni leurs clés d'enregistrement. Le thème choisi sur le portail (espace-cours-theme-v1) s'applique
# aux ressources ; les anciens réglages (rev_theme, revisions-espacees:theme) sont repris puis tenus à jour.
COUCHE_TETE = r"""<script id="ec-theme">
(function(){try{
  var L = localStorage, d = document.documentElement, K = "espace-cours-theme-v1", ANCIENNES = ["rev_theme", "revisions-espacees:theme"], t = null;
  try { t = JSON.parse(L.getItem(K)); } catch(e){}
  if (t !== "dark" && t !== "light"){
    for (var i = 0; i < ANCIENNES.length && t === null; i++){ var a = L.getItem(ANCIENNES[i]); if (a === "dark" || a === "light") t = a; }
    if (t) L.setItem(K, JSON.stringify(t));
  }
  function garder(v){ try { L.setItem(K, JSON.stringify(v)); ANCIENNES.forEach(function(c){ L.setItem(c, v); }); } catch(e){} }
  if (t === "dark" || t === "light"){ d.setAttribute("data-theme", t); garder(t); }
  /* 10.12.2026 : sans choix de l'élève, thème clair par défaut (et non le réglage de l'appareil). Enregistré pour que
     les pages qui lisent elles-mêmes rev_theme ou le réglage de l'appareil restent aussi en clair. */
  else { t = "light"; d.setAttribute("data-theme", t); garder(t); }
  /* Après le chargement seulement : un changement de thème vient alors de l'élève (bouton de la page ou de la barre) */
  addEventListener("load", function(){
    new MutationObserver(function(){ var v = d.getAttribute("data-theme"); if (v === "dark" || v === "light") garder(v); })
      .observe(d, { attributes: true, attributeFilter: ["data-theme"] });
  });
}catch(e){}})();
</script>
<!-- Identité Geist, étape 6 (10.12.2026) : Geist partout. Les anciens noms (Atkinson, Bricolage) encore écrits dans
     certaines pages désignent désormais le même fichier Geist, sans toucher la page. -->
<style id="ec-polices">
@font-face{font-family:"Geist";src:url("../polices/geist-variable.woff2") format("woff2");font-weight:100 900;font-display:swap}
@font-face{font-family:"Atkinson Hyperlegible Next";src:url("../polices/geist-variable.woff2") format("woff2");font-weight:100 900;font-display:swap}
@font-face{font-family:"Bricolage Grotesque";src:url("../polices/geist-variable.woff2") format("woff2");font-weight:100 900;font-display:swap}
body :is(button,input,select,textarea){font-family:inherit}
</style>
"""

ICONES_QUIZ = """<style id="ec-icones">@font-face{font-family:"Material Symbols Rounded";font-style:normal;font-weight:500;font-display:block;src:url("../polices/material-symbols-rounded-quiz.woff2") format("woff2")}</style>
"""

# Identité Geist, étape 6 (10.12.2026) : icône d'onglet des ressources (sans elle, le navigateur cherche favicon.ico, absent)
ICONE_ONGLET = """<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 48 48'%3E%3Cg transform='rotate(-3 24 24)'%3E%3Crect x='5' y='5' width='38' height='38' rx='9' fill='%236B4EFF'/%3E%3Cpath fill='%23fff' transform='translate(24 24.5) scale(.05 -.05) translate(-310 -269)' d='M314 -12Q230 -12 167 23Q104 58 69 121Q34 184 34 269Q34 354 69 417Q104 479 166 515Q229 550 313 550Q397 550 458 514Q520 479 553 413Q586 347 586 256V224H212Q215 168 243 140Q272 113 317 113Q351 113 374 126Q397 140 407 171L579 161Q557 77 486 33Q415 -12 314 -12ZM212 322H412Q410 375 383 402Q356 428 313 428Q272 428 244 400Q217 372 212 322Z'/%3E%3C/g%3E%3C/svg%3E">
"""
# Identité Geist, étape 6 (10.12.2026) : fine bande de la couleur de la matière en haut de la barre (DESIGN.md)
COULEURS_MATIERES = {"economie": "#2FD39A", "marketing": "#FF8FB1", "finances": "#FFD84D", "numerique": "#7CCBFF",
                     "entreprise": "#C9BBFF", "autre": "#D9D2C5"}

# Identité Geist, étape 2 (10.12.2026) : logo en texte, « t'as » à l'encre et « COMPRIS ? » (nom du 29.12.2026) sur étiquette violette penchée
LOGO = '<span class="ec-logo" aria-hidden="true"><span class="ec-espace">t\'as</span><span class="ec-cours">COMPRIS ?</span></span>'


# Identité Geist, étape 2 (10.12.2026) : barre claire, Geist, couleurs de la charte (DESIGN.md)
BARRE_RETOUR = r"""<nav id="ec-retour" aria-label="T'as compris ?" style="--ec-m:__MATIERE__"><a href="../__CIBLE__"><span class="ec-fleche" aria-hidden="true">&larr;</span>__LOGO__<span class="ec-lib">T'as compris ?, retour</span></a>__BOUTON_THEME__</nav>
<style>
#ec-retour{all:initial;box-shadow:inset 0 4px 0 var(--ec-m,#D9D2C5);padding-top:10px!important;--ec-fond:#F5F2EC;--ec-encre:#111014;--ec-trait:#DDD7CC;--ec-focus:#111014;--ec-violet:#6B4EFF;display:flex;align-items:center;justify-content:space-between;gap:12px;box-sizing:border-box;background:var(--ec-fond);color:var(--ec-encre);border-bottom:1px solid var(--ec-trait);padding:6px 12px;padding-left:max(12px,env(safe-area-inset-left,0px));padding-right:max(12px,env(safe-area-inset-right,0px));font:700 15px/1.3 "Geist","Segoe UI",Roboto,system-ui,sans-serif}
:root[data-theme="dark"] #ec-retour{--ec-fond:#121016;--ec-encre:#F3F0EA;--ec-trait:#34303C;--ec-focus:#F3F0EA}
#ec-retour a,#ec-retour button{all:initial;box-sizing:border-box;display:inline-flex;align-items:center;gap:10px;min-height:44px;padding:0 8px;border-radius:999px;color:var(--ec-encre);font:inherit;cursor:pointer}
#ec-retour svg{width:24px;height:24px;flex:none;display:block}
#ec-retour .ec-fleche{font-size:20px;line-height:1}
#ec-retour .ec-logo{display:inline-flex;align-items:center;gap:5px;font:700 16px/1 "Geist","Segoe UI",system-ui,sans-serif}
#ec-retour .ec-cours{display:inline-block;font-size:20px;letter-spacing:.03em;background:var(--ec-violet);color:#FFFFFF;padding:1px 7px 3px;border-radius:5px;transform:rotate(-3deg);white-space:nowrap}
#ec-retour .ec-lib{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
#ec-retour button{width:44px;justify-content:center;padding:0;box-shadow:inset 0 0 0 1.5px var(--ec-trait)}
#ec-retour button svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
@media (hover:hover){#ec-retour a:hover .ec-espace{text-decoration:underline;text-underline-offset:3px}}
#ec-retour a:focus-visible,#ec-retour button:focus-visible{outline:3px solid var(--ec-focus);outline-offset:2px}
@media (pointer:coarse){#ec-retour a,#ec-retour button{min-height:44px}#ec-retour button{width:44px}}
@media print{#ec-retour{display:none}}
</style>
"""

BOUTON_THEME = ('<button type="button" id="ec-theme-btn" aria-label="Changer de thème (clair ou sombre)" title="Thème clair ou sombre">'
                '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 3a9 9 0 1 0 9 9A7 7 0 0 1 12 3z"/></svg></button>')

SCRIPT_BARRE = r"""<script>
/* Hors de claude.ai : l'enregistrement d'un fichier (capacité « downloads ») passe par un téléchargement ordinaire */
if (!window.claude) window.claude = { use: function(nom){
  if (nom !== "downloads") return Promise.resolve(null);
  return Promise.resolve({ save: function(o){
    var type = /\.html?$/i.test(o.filename) ? "text/html" : /\.json$/i.test(o.filename) ? "application/json" : "text/plain";
    var url = URL.createObjectURL(o.data instanceof Blob ? o.data : new Blob([o.data], { type: type + ";charset=utf-8" }));
    var a = document.createElement("a"); a.href = url; a.download = o.filename || "fichier.txt";
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function(){ URL.revokeObjectURL(url); }, 4000);
    return Promise.resolve();
  } });
} };
(function(){
  var nav = document.getElementById("ec-retour"), a = nav.querySelector("a");
  /* Barre sur toute la largeur, quelle que soit la marge de la page */
  /* Calcul après chargement des styles de la page, qui peuvent venir après la barre */
  function ajuster(){
    try {
      var b = getComputedStyle(document.body), px = function(v){ return parseFloat(v) || 0; };
      var haut = px(b.paddingTop) + px(b.marginTop), g = px(b.paddingLeft) + px(b.marginLeft), d = px(b.paddingRight) + px(b.marginRight);
      if (g > 64 || d > 64) g = d = 0; /* page centrée par ses marges : on laisse la barre dans la colonne */
      nav.style.margin = (-haut) + "px " + (-d) + "px " + haut + "px " + (-g) + "px";
    } catch(x){}
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", ajuster); else ajuster();
  addEventListener("load", ajuster); addEventListener("resize", ajuster);
  var bt = document.getElementById("ec-theme-btn");
  if (bt) bt.addEventListener("click", function(){
    var d = document.documentElement, v = d.getAttribute("data-theme");
    if (v !== "dark" && v !== "light") v = matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
    d.setAttribute("data-theme", v === "dark" ? "light" : "dark");
  });
  /* Série de jours (23.12.2026) : le jour compte après trois minutes de travail cumulées, pas à la simple ouverture. Une seconde compte si la page est visible
     et si l'élève a agi depuis moins de 45 secondes. Les flashcards appellent EC_JOUR en fin de séance. Tout reste sur l'appareil. */
  function jourLocal(){ var d = new Date(); return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2); }
  function jourCompte(){ try { return (JSON.parse(localStorage.getItem("espace-cours-serie-v1") || "[]") || []).indexOf(jourLocal()) >= 0; } catch(x){ return true; } }
  window.EC_JOUR = function(){
    try {
      var jours = JSON.parse(localStorage.getItem("espace-cours-serie-v1") || "[]"); if (!Array.isArray(jours)) jours = [];
      if (jours.indexOf(jourLocal()) < 0){ jours.push(jourLocal()); jours.sort(); localStorage.setItem("espace-cours-serie-v1", JSON.stringify(jours.slice(-60))); }
    } catch(x){}
  };
  var agi = Date.now();
  ["pointerdown", "keydown", "scroll", "input"].forEach(function(t){ addEventListener(t, function(){ agi = Date.now(); }, {passive:true, capture:true}); });
  setInterval(function(){
    if (document.hidden || Date.now() - agi > 45000 || jourCompte()) return;
    try {
      var t = JSON.parse(localStorage.getItem("espace-cours-travail-v1") || "null"); if (!t || t.j !== jourLocal() || !(t.s >= 0)) t = {j:jourLocal(), s:0};
      t.s += 5; localStorage.setItem("espace-cours-travail-v1", JSON.stringify(t)); if (t.s >= 180) window.EC_JOUR();
    } catch(x){}
  }, 5000);
  /* Étape 9 (09.12.2026) : ouverte depuis un cours (?depuis=cfc-b4), la flèche ramène à ce cours */
  try { var dp = new URLSearchParams(location.search).get("depuis"); if (dp && /^[a-z0-9-]+$/.test(dp)) a.setAttribute("href", "../#" + dp); } catch(x){}
  a.addEventListener("click", function(e){
    try {
      var r = document.referrer;
      if (r && new URL(r).origin === location.origin && history.length > 1){ e.preventDefault(); history.back(); }
    } catch(x){}
  });
})();
</script>
"""


POLICE_SANS = re.compile(r"((?:font-family|--police|--font|--f|--f-texte)\s*:\s*)(?![^;}{]*monospace)(?=[^;}{]*sans-serif)")
POLICE_COURTE = re.compile(r"((?<![-\w])font\s*:\s*[^;{}]*?\d(?:px|em|rem|%)(?:/[\d.]+(?:px|em|rem|%)?)?\s+)(?![^;}{]*monospace)(?=[^;}{]*sans-serif)")
GOOGLE = re.compile(r"<link[^>]+fonts\.(?:googleapis|gstatic)\.com[^>]*>\n?", re.I)


def couche_commune(t):
    """Carnet vif (08.12.2026) : polices du site, thème partagé. Seuls les styles changent, jamais la logique."""
    t = GOOGLE.sub("", t)  # plus de requête vers Google : les polices viennent de ../polices/
    def styles(m):  # dans les blocs <style> seulement : la police sans empattement de la page devient Geist (étape 6, 10.12.2026)
        s = POLICE_SANS.sub(lambda x: x.group(1) + '"Geist",', m.group(0))
        return POLICE_COURTE.sub(lambda x: x.group(1) + '"Geist",', s)
    t = re.sub(r"<style[^>]*>.*?</style>", styles, t, flags=re.S | re.I)
    tete = COUCHE_TETE + (ICONES_QUIZ if "Material Symbols" in t else "") + ("" if re.search(r"rel=[\"']?(?:shortcut )?icon", t, re.I) else ICONE_ONGLET)
    m = re.search(r"<head[^>]*>", t, re.I)
    return t[:m.end()] + "\n" + tete + t[m.end():] if m else tete + t


def erreur(msg):
    print("ERREUR :", msg); sys.exit(1)


def json_dans_html(data):
    return json.dumps(data, ensure_ascii=False).replace("</", "<\\/")


def matieres_par_page(data):
    """Identité Geist, étape 6 (10.12.2026) : matière du premier cours qui cite chaque page locale."""
    m = {}
    for f in data["filieres"]:
        for c in f["cours"]:
            for ch in c["chapitres"]:
                for r in ch["ressources"]:
                    for cle in ("url", "exemple"):
                        mm = LOCAL.match(r.get(cle) or "")
                        if mm: m.setdefault(mm.group(1), c.get("matiere") if c.get("matiere") in COULEURS_MATIERES else "autre")
    return m


def ressources_par_cours(data):
    """Premier cours qui cite chaque page locale (pour le lien de retour quand on arrive directement)."""
    m = {}
    for f in data["filieres"]:
        for c in f["cours"]:
            for ch in c["chapitres"]:
                for r in ch["ressources"]:
                    for cle in ("url", "exemple"):
                        mm = LOCAL.match(r.get(cle) or "")
                        if not mm: continue
                        if c.get("jeux"): ancre = "jeux-" + f["id"]
                        elif c.get("bureau"): ancre = "bureau-" + f["id"]
                        else: ancre = c["id"]
                        m.setdefault(mm.group(1), ancre)
    return m


def balises_partage(titre, description, adresse):
    """22.12.2026 : aperçu d'un lien partagé (Classroom, WhatsApp, Teams) et description pour les moteurs de recherche. Aucun appel externe."""
    e = lambda x: html.escape(x, quote=True)
    img = BASE + "partage/apercu.png"
    return (f'<meta name="description" content="{e(description)}">\n<meta property="og:type" content="website">\n'
            f'<meta property="og:site_name" content="T\'as compris ?">\n<meta property="og:locale" content="fr_CH">\n'
            f'<meta property="og:title" content="{e(titre)}">\n<meta property="og:description" content="{e(description)}">\n'
            f'<meta property="og:url" content="{e(adresse)}">\n<meta property="og:image" content="{img}">\n'
            f'<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
            f'<meta property="og:image:alt" content="T\'as compris ? Ton espace de révision">\n<meta name="twitter:card" content="summary_large_image">\n')


def descriptions_ressources(data):
    """Phrase d'aperçu de chaque page, d'après le premier cours visible qui la cite. Rien de caché n'est repris."""
    m = {}
    for f in donnees_publiques(data)["filieres"]:
        for c in f["cours"]:
            for ch in c["chapitres"]:
                for r in ch["ressources"]:
                    for cle in ("url", "exemple"):
                        mm = LOCAL.match(r.get(cle) or "")
                        if mm: m.setdefault(mm.group(1), f'{c.get("classe") or f["nom"]}, {c["titre"]}. Ressource interactive, à ouvrir sans compte, sur téléphone ou ordinateur.')
    return m


# 22.12.2026 : page d'erreur du site (GitHub Pages sert docs/404.html à toute adresse inconnue, d'où les adresses complètes)
PAGE_404 = """<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Page introuvable · T'as compris ?</title><meta name="robots" content="noindex">
<script>try{var t=JSON.parse(localStorage.getItem("espace-cours-theme-v1"));if(t==="dark")document.documentElement.setAttribute("data-theme",t);}catch(e){}</script>
<style>
@font-face{font-family:"Geist";src:url("__BASE__polices/geist-variable.woff2") format("woff2");font-weight:100 900;font-display:swap}
:root{--fond:#F5F2EC;--encre:#111014;--sur:#FFFFFF;--doux:#3F3A47;color-scheme:light}
:root[data-theme="dark"]{--fond:#121016;--encre:#F3F0EA;--sur:#121016;--doux:#CBC6D4;color-scheme:dark}
*{box-sizing:border-box}body{margin:0;min-height:100vh;display:grid;align-content:center;background:var(--fond);color:var(--encre);font:18px/1.55 "Geist",system-ui,sans-serif}
main{width:100%;max-width:640px;margin:0 auto;padding:32px 20px}
.logo{font-weight:700;font-size:18px;display:flex;align-items:center;gap:6px;margin:0}
.logo b{font-size:23px;letter-spacing:.03em;background:#6B4EFF;color:#FFFFFF;padding:1px 8px 3px;border-radius:5px;transform:rotate(-3deg)}
h1{font-size:clamp(40px,11vw,68px);line-height:1.02;letter-spacing:-.035em;margin:36px 0 16px}p{margin:0 0 28px;color:var(--doux)}
nav{display:flex;flex-wrap:wrap;gap:12px}
a{display:inline-flex;align-items:center;min-height:48px;padding:0 22px;border-radius:999px;border:1.5px solid var(--encre);color:var(--encre);font-weight:700;text-decoration:none}
a:first-child{background:var(--encre);color:var(--sur)}a:focus-visible{outline:3px solid var(--encre);outline-offset:3px}
</style></head><body><main>
<p class="logo" style="color:inherit">t'as <b>COMPRIS ?</b></p>
<h1>Cette page n'existe pas</h1>
<p>L'adresse est peut-être incomplète. Retrouvez l'exercice depuis l'accueil ou dans la liste des cours.</p>
<nav aria-label="Continuer"><a href="__BASE__">Aller à l'accueil</a><a href="__BASE__#tous-les-cours">Voir tous les cours</a></nav>
</main></body></html>
"""


def verifier(data):
    noms = {p.stem for p in (SRC / "ressources").glob("*.html")}
    manquants, ids = [], set()
    for f in data["filieres"]:
        for c in f["cours"]:
            if c["id"] in ids: erreur(f"identifiant de cours en double : {c['id']}")
            ids.add(c["id"])
            for ch in c["chapitres"]:
                vus = set()
                for r in ch["ressources"]:
                    if r["id"] in vus: erreur(f"identifiant de ressource en double : {c['id']}/{ch['id']}/{r['id']}")
                    vus.add(r["id"])
                    for cle in ("url", "exemple"):
                        u = r.get(cle) or ""
                        mm = LOCAL.match(u)
                        if u.startswith("ressources/") and not mm: erreur(f"lien local mal formé : {u}")
                        if mm and mm.group(1) not in noms: manquants.append(u)
    if manquants: erreur("pages introuvables dans src/ressources : " + ", ".join(manquants))
    return noms


def avancements(noms):
    """Carnet vif, étape 6 (08.12.2026) : où chaque révision à thèmes garde ses résultats, pour les afficher en lecture seule sur la page de cours."""
    a = {}
    for nom in sorted(noms):
        t = (SRC / "ressources" / f"{nom}.html").read_text(encoding="utf8")
        fam = couche_ressources.famille(t)
        d = couche_ressources.descripteur(t) if fam == "revisions-a-themes" else             couche_ressources.descripteur_espacees(t) if fam == "revisions-compactes" else None  # étape 8 (08.12.2026)
        if d: a[f"ressources/{nom}.html"] = d
    return a


# Étape 9 (09.12.2026) : « Révisions espacées, chapitre N » ouvre la page sur les chapitres du cours (?chapitres=…&depuis=…)
BRANCHES_ESPACEES = {"cfc-b4": "B4 Économie", "cfc-dco-e12": "DCO E1-E2", "cfc-comptabilite": "Comptabilité"}


def cartes_flashcards():
    """Identifiants des cartes de chaque paquet, pour que l'accueil compte les cartes à revoir (Révision du jour, 22.12.2026)."""
    out = {}
    for p in sorted((SRC / "ressources").glob("flashcards-*.html")):
        m = re.search(r'<script[^>]*id="fc-data"[^>]*>(.*?)</script>', p.read_text(encoding="utf-8"), re.S)
        if m: out[p.stem] = {q["id"]: [c["id"] for c in q["cartes"]] for q in json.loads(m.group(1))["paquets"]}
    return out


def liens_espacees(data):
    p = SRC / "ressources" / "revisions-espacees.html"
    if not p.exists(): return {}
    chs = re.findall(r'\{ id: "([a-z0-9]+)", titre: "([^"]*)", branche: "([^"]*)"', p.read_text(encoding="utf8"))
    out = {}
    for f in data["filieres"]:
        for c in f["cours"]:
            br = BRANCHES_ESPACEES.get(c["id"])
            for ch in c.get("chapitres", []):
                for r in ch["ressources"]:
                    if (r.get("url") or "") != "ressources/revisions-espacees.html" or not br: continue
                    m = re.match(r"chapitre\s+(\d+)", ch.get("titre", ""), re.I)
                    suite = r.get("titre", "").split(",", 1)[-1].strip().lower()
                    ids = [i for i, ti, b in chs if b == br and (ti.startswith(f"Ch. {m.group(1)},") if m else ti.lower() == suite)]
                    if ids: out[f'{c["id"]}|{r["id"]}'] = "chapitres=" + ",".join(ids) + "&depuis=" + c["id"]
    return out


def donnees_publiques(data):
    """Étape 12 (09.12.2026) : le site GitHub n'a pas de mode édition, il ne publie donc que ce que les élèves voient.
    Chapitres cachés (visible: false, quiz Kahoot de l'enseignant), « Corrections en vidéo » vides et chapitres des cours
    archivés sont retirés des données publiées. Le cours archivé garde son identifiant : son adresse affiche « cours archivé »."""
    d = copy.deepcopy(data)
    for f in d["filieres"]:
        for c in f["cours"]:
            if c.get("archive"): c["chapitres"] = []
            else: c["chapitres"] = [ch for ch in c["chapitres"] if ch.get("visible") and not (ch.get("id") == "corrections-video" and not ch.get("ressources"))]
    return d


def version_github(gabarit, data, noms):
    page = gabarit.replace("__SITE_DATA__", json_dans_html(donnees_publiques(data))).replace("__LIEN_SITE__", BASE)
    page = page.replace("__AVANCEMENT_DATA__", json_dans_html(avancements(noms)))
    page = page.replace("__ESPACEES_DATA__", json_dans_html(liens_espacees(data)))
    page = page.replace("__FLASHCARDS_DATA__", json_dans_html(cartes_flashcards()))
    page = page.replace("<html>", '<html lang="fr">', 1)
    k = page.find("</head>")
    page = page[:k] + balises_partage("T'as compris ? Ton espace de révision", "Cours, exercices et révisions pour les classes de commerce, préqualifiant, AFP, CFC et maturité professionnelle. Correction immédiate, sans compte.", BASE) + page[k:]
    appli = CONFIG.get("application", False) is True  # étape 10 (09.12.2026) : interrupteur de l'application installable
    if appli:
        k = page.find("</head>")
        v_appli = application.version(RACINE)
        page = page[:k] + application.TETE_PORTAIL.replace("__VERSION__", v_appli) + page[k:]
    k = page.rfind("</body>")  # la dernière : le code du portail contient lui-même « </body> » dans une chaîne
    page = page[:k] + CLIC_MEME_ONGLET + page[k:] if k >= 0 else page + CLIC_MEME_ONGLET
    if DOCS.exists(): shutil.rmtree(DOCS)
    (DOCS / "ressources").mkdir(parents=True)
    (DOCS / ".nojekyll").write_text("", encoding="utf8")
    (DOCS / "index.html").write_text(page, encoding="utf8")
    # Carnet vif (08.12.2026) : polices servies depuis le site, plus aucune requête vers Google
    if (SRC / "polices").is_dir(): shutil.copytree(SRC / "polices", DOCS / "polices")
    shutil.copytree(SRC / "partage", DOCS / "partage")
    (DOCS / "404.html").write_text(PAGE_404.replace("__BASE__", BASE), encoding="utf8")
    descriptions = descriptions_ressources(data)
    cours = ressources_par_cours(data)
    matieres = matieres_par_page(data)
    for nom in sorted(noms):
        t = (SRC / "ressources" / f"{nom}.html").read_text(encoding="utf8").replace("__BASE__", BASE)
        # Bouton thème dans la barre seulement si la page sait passer en sombre et n'a pas déjà son propre bouton
        bouton = BOUTON_THEME if ('data-theme="dark"' in t or "data-theme=dark" in t) and not re.search(r"rev_theme|revisions-espacees:theme", t) else ""
        t = couche_commune(t)
        mt, mh = re.search(r"<title>([^<]*)</title>", t, re.I), re.search(r"<head[^>]*>", t, re.I)
        partage = balises_partage(html.unescape(mt.group(1)).strip() if mt else "T'as compris ?", descriptions.get(nom, "Ressource interactive, à ouvrir sans compte, sur téléphone ou ordinateur."), f"{BASE}ressources/{nom}.html")
        if re.search(r"<meta[^>]+name=[\"']description", t, re.I): partage = partage.split("\n", 1)[1]  # la page a déjà sa description
        if mh: t = t[:mh.end()] + "\n" + partage + t[mh.end():]
        t, _, _ = couche_ressources.appliquer(t)
        barre = (BARRE_RETOUR.replace("__CIBLE__", "#" + cours[nom] if nom in cours else "").replace("__LOGO__", LOGO)
                 .replace("__MATIERE__", COULEURS_MATIERES[matieres.get(nom, "autre")])
                 .replace("__BOUTON_THEME__", bouton) + SCRIPT_BARRE + (application.SCRIPT_RESSOURCE if appli else ""))
        m = re.search(r"<body[^>]*>", t, re.I)
        t = t[:m.end()] + "\n" + barre + t[m.end():] if m else barre + t
        (DOCS / "ressources" / f"{nom}.html").write_text(t, encoding="utf8")
    application.construire(DOCS, appli, v_appli if appli else None)  # en dernier : la version du service worker est l'empreinte de tout docs/
    return len(noms)


def version_artefact(gabarit, data):
    d = copy.deepcopy(data)
    mode = CONFIG["liens_dans_artefact"]
    for f in d["filieres"]:
        for c in f["cours"]:
            for ch in c["chapitres"]:
                for r in ch["ressources"]:
                    for cle, cle_art in (("url", "artefact"), ("exemple", "exempleArtefact")):
                        art = r.pop(cle_art, None)
                        u = r.get(cle) or ""
                        if mode == "claude" and art: r[cle] = art
                        elif LOCAL.match(u): r[cle] = BASE + u
    page = gabarit.replace("__SITE_DATA__", json_dans_html(d)).replace("__LIEN_SITE__", CONFIG["lien_artefact_portail"])
    ARTEFACT.mkdir(exist_ok=True)
    (ARTEFACT / "index.html").write_text(page, encoding="utf8")
    return d


def gabarit_artefact():
    """L'artefact garde son propre gabarit, figé : le portail GitHub peut évoluer librement."""
    p = SRC / "portail_artefact.html"
    return (p if p.exists() else SRC / "portail.html").read_text(encoding="utf8")


def main():
    gabarit = (SRC / "portail.html").read_text(encoding="utf8")
    if gabarit.count("__SITE_DATA__") != 1: erreur("la marque __SITE_DATA__ doit apparaître une fois dans src/portail.html")
    data = json.loads((SRC / "donnees" / "site.json").read_text(encoding="utf8"))
    maitrise.executer()  # Mode maîtrise (13.12.2026) : pages maitrise-*.html générées avant tout le reste
    qualite_questions.resume()  # Qualité des questions (14.12.2026) : signale sans bloquer
    noms = verifier(data)
    n = version_github(gabarit, data, noms)
    version_artefact(gabarit_artefact(), data)
    print(f"docs/ construit ({n} ressources), artefact/index.html construit (liens {CONFIG['liens_dans_artefact']})")
    # Étape 12 (09.12.2026) : filet de sécurité, les contrôles avant publication tournent à chaque construction
    import verifier as filet
    bilan = filet.controler(RACINE)
    filet.afficher(bilan)
    if bilan.bloquants: sys.exit(1)


if __name__ == "__main__":
    main()
