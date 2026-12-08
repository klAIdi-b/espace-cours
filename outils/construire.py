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
import copy, json, re, shutil, sys
from pathlib import Path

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
<style id="github-style">a[href^="ressources/"] svg.ic{display:none}</style>
"""

BARRE_RETOUR = r"""<nav id="ec-retour" aria-label="Espace cours"><a href="../__CIBLE__">&larr; Espace cours</a></nav>
<style>
#ec-retour{all:initial;display:block;box-sizing:border-box;background:#1F4E78;padding:6px 16px;padding-left:max(16px,env(safe-area-inset-left,0px));font:600 15px/1.3 "Source Sans 3","Segoe UI",Roboto,system-ui,sans-serif}
#ec-retour a{all:initial;display:inline-flex;align-items:center;min-height:32px;color:#FFFFFF;font:inherit;cursor:pointer}
#ec-retour a:hover{text-decoration:underline}
#ec-retour a:focus-visible{outline:2px solid #FFFFFF;outline-offset:2px;border-radius:4px}
@media (pointer:coarse){#ec-retour a{min-height:44px}}
@media print{#ec-retour{display:none}}
</style>
<script>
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
  a.addEventListener("click", function(e){
    try {
      var r = document.referrer;
      if (r && new URL(r).origin === location.origin && history.length > 1){ e.preventDefault(); history.back(); }
    } catch(x){}
  });
})();
</script>
"""


def erreur(msg):
    print("ERREUR :", msg); sys.exit(1)


def json_dans_html(data):
    return json.dumps(data, ensure_ascii=False).replace("</", "<\\/")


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


def version_github(gabarit, data, noms):
    page = gabarit.replace("__SITE_DATA__", json_dans_html(data)).replace("__LIEN_SITE__", BASE)
    page = page.replace("<html>", '<html lang="fr">', 1)
    k = page.rfind("</body>")  # la dernière : le code du portail contient lui-même « </body> » dans une chaîne
    page = page[:k] + CLIC_MEME_ONGLET + page[k:] if k >= 0 else page + CLIC_MEME_ONGLET
    if DOCS.exists(): shutil.rmtree(DOCS)
    (DOCS / "ressources").mkdir(parents=True)
    (DOCS / ".nojekyll").write_text("", encoding="utf8")
    (DOCS / "index.html").write_text(page, encoding="utf8")
    cours = ressources_par_cours(data)
    for nom in sorted(noms):
        t = (SRC / "ressources" / f"{nom}.html").read_text(encoding="utf8").replace("__BASE__", BASE)
        barre = BARRE_RETOUR.replace("__CIBLE__", "#" + cours[nom] if nom in cours else "")
        m = re.search(r"<body[^>]*>", t, re.I)
        t = t[:m.end()] + "\n" + barre + t[m.end():] if m else barre + t
        (DOCS / "ressources" / f"{nom}.html").write_text(t, encoding="utf8")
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
    noms = verifier(data)
    n = version_github(gabarit, data, noms)
    version_artefact(gabarit_artefact(), data)
    print(f"docs/ construit ({n} ressources), artefact/index.html construit (liens {CONFIG['liens_dans_artefact']})")


if __name__ == "__main__":
    main()
