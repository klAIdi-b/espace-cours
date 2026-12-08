"""Carnet vif, étape 6 (08.12.2026) : couche « Carnet vif » des ressources, famille par famille.

Appelé par construire.py pour chaque page de src/ressources/ (qui n'est jamais modifiée).
- reconnaît la famille de gabarit d'une page par ses variables de couleur ;
- redéfinit ces variables avec la palette du carnet, en clair et en sombre (spécificité plus forte que
  celle de la page, aucune règle de la page n'est retirée) ;
- donne aux textes blancs posés sur une couleur d'action la couleur prévue sur cette action ;
- déclare la langue (lang="fr") ;
- pour le moteur des révisions à thèmes : repères en CSS (en-tête allégé pendant une série, barre de thème
  collante, bouton au pouce), noms explicites des boutons « Commencer », et un bilan « thèmes réussis »
  lu dans l'enregistrement de la page, en lecture seule.
Aucune logique de page n'est remplacée, aucune clé d'enregistrement n'est écrite ni renommée.
"""
import json, re

# Palette du carnet (voir DESIGN.md)
CLAIR = dict(fond="#F7F4EE", surface="#FFFFFF", surface2="#EFEBE3", encre="#16151C", doux="#5C5A66",
             trait="#D9D3C7", action="#16151C", action_fonce="#34323E", sur_action="#F7F4EE",
             ok="#1F6B45", ok_pale="#DDF5E6", ko="#B3261E", ko_pale="#FCE8E6", focus="#16151C")
SOMBRE = dict(fond="#121116", surface="#1C1B22", surface2="#26252E", encre="#F4F2EC", doux="#A8A6B2",
              trait="#3A3944", action="#C8F23C", action_fonce="#B2D92E", sur_action="#121116",
              ok="#B4F5CB", ok_pale="#173A27", ko="#F2A099", ko_pale="#3A1F1D", focus="#C8F23C")

# Familles : signature (variables présentes) et correspondance variable de la page -> rôle du carnet
FAMILLES = {
    "au-bureau": ({"--bleu", "--bulle", "--ligne"}, {
        "--fond": "fond", "--surface": "surface", "--texte": "encre", "--doux": "doux", "--ligne": "trait",
        "--bleu": "action", "--bleu-clair": "surface2", "--bulle": "surface2", "--orange": "action",
        "--orange-fonce": "action_fonce", "--vert": "ok", "--vert-fond": "ok_pale", "--rouge": "ko", "--rouge-fond": "ko_pale"}),
    "revisions-compactes": ({"--he", "--pr", "--so"}, {
        "--bg": "fond", "--sf": "surface", "--ink": "encre", "--mu": "doux", "--li": "trait", "--he": "encre",
        "--pr": "action", "--pi": "sur_action", "--so": "surface2", "--ac": "action",
        "--ok": "ok", "--oks": "ok_pale", "--ko": "ko", "--kos": "ko_pale"}),
    "revisions-a-themes": ({"--heading", "--primary", "--soft"}, {
        "--bg": "fond", "--surface": "surface", "--ink": "encre", "--muted": "doux", "--line": "trait",
        "--heading": "encre", "--primary": "action", "--primary-ink": "sur_action", "--soft": "surface2",
        "--accent": "action", "--accent-soft": "surface2", "--track": "surface2",
        "--ok": "ok", "--ok-soft": "ok_pale", "--ko": "ko", "--ko-soft": "ko_pale"}),
    "mini-jeux": ({"--juste", "--faux", "--segment"}, {
        "--fond": "fond", "--surface": "surface", "--texte": "encre", "--doux": "doux", "--bord": "trait",
        "--titre": "encre", "--bleu": "action", "--clair": "surface2", "--segment": "surface2",
        "--orange": "action", "--action": "action",
        "--juste": "ok", "--juste-fond": "ok_pale", "--faux": "ko", "--faux-fond": "ko_pale"}),
}
# Les ateliers (et fonctions-excel-e3) partagent les variables des révisions à thèmes.
ROLES_FORTS = {"action", "action_fonce"}  # rôles qui servent de fond aux boutons
BLANC = re.compile(r"^\s*(#fff|#ffffff|white)\s*(!important)?\s*$", re.I)


def famille(t):
    noms = set()
    for b in re.findall(r":root[^{]*\{([^}]*)\}", t):
        noms |= set(re.findall(r"(--[\w-]+)\s*:", b))
    for nom, (signature, _) in FAMILLES.items():
        if signature <= noms:
            return nom
    return None


def _bloc(table, theme):
    return ";".join(f"{v}:{theme[r]}" for v, r in table.items()) + \
        f";--ec-sur-action:{theme['sur_action']};--ec-action:{theme['action']};--ec-focus:{theme['focus']};--ec-titre:{theme['encre']}"


def _blanc_sur_action(t, table):
    """Sélecteurs dont le texte est blanc en dur sur un fond de couleur d'action : ce texte prend --ec-sur-action."""
    fortes = {v for v, r in table.items() if r in ROLES_FORTS}
    sels = []
    for css in re.findall(r"<style[^>]*>(.*?)</style>", t, re.S | re.I):
        css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
        for sel, corps in re.findall(r"([^{}@]+)\{([^{}]*)\}", css):
            decl = dict((p.strip().lower(), v.strip()) for p, v in re.findall(r"([\w-]+)\s*:\s*([^;]+)", corps))
            fond = decl.get("background") or decl.get("background-color") or ""
            if BLANC.match(decl.get("color", "")) and any(f"var({v})" in fond for v in fortes):
                sels.append(sel.strip())
    return sels


CSS_THEMES = """
/* Moteur des révisions à thèmes : repères */
body:has(#app .stage) .site-head .kicker,body:has(#app .stage) .site-head .rule,body:has(#app .stage) .site-head .sub{display:none}
body:has(#app .stage) .site-head{margin-bottom:8px}
body:has(#app .stage) .site-head h1{font-size:1.25rem}
#app .topbar{position:sticky;top:0;z-index:5;background:var(--bg);padding-top:8px;padding-bottom:8px;border-bottom:1px solid var(--line)}
#app .linkbtn{min-height:44px;padding:0 14px;border-radius:999px;border:1.5px solid var(--line);text-decoration:none;display:inline-flex;align-items:center}
#app .progress{height:10px;border-radius:99px}
#app .progress>div{background:#B4F5CB;box-shadow:inset 0 0 0 1.5px #16151C;border-radius:99px}
#app .btn{border-radius:999px;min-height:48px}
@media (max-width:620px){#app .stage .actions{position:sticky;bottom:0;z-index:4;background:var(--surface);padding:10px 0;margin-bottom:-10px}}
.ec-bilan{display:grid;gap:8px;margin:0 0 16px;padding:14px 16px;border-radius:18px;background:var(--surface);border:1.5px solid var(--line)}
.ec-bilan b{font-size:1.1rem;color:var(--ink)}
.ec-bilan .ec-segs{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:6px}
.ec-bilan .ec-segs i{height:10px;border-radius:99px;background:var(--soft);box-shadow:inset 0 0 0 1px var(--muted)}
.ec-bilan .ec-segs i.ok{background:#B4F5CB;box-shadow:inset 0 0 0 1.5px #16151C}
.ec-bilan .ec-segs i.part{background:linear-gradient(90deg,#B4F5CB var(--p),var(--soft) 0);box-shadow:inset 0 0 0 1.5px #16151C}
.ec-bilan small{color:var(--muted)}
"""

# Lecture seule de l'avancement d'une révision à thèmes : même fonction que sur la page de cours du portail
LIRE_AVANCEMENT_JS = r"""function ecAvancement(d){
  try {
    var o = JSON.parse(localStorage.getItem(d.cle) || "null"); if (!o || typeof o !== "object") o = {};
    var src = d.mode === "th" ? (o.th || {}) : d.mode === "best" ? (o.best || {}) : o;
    return d.themes.map(function(t){
      var r = src[t.id];
      if (d.mode === "best") return typeof r === "number" ? {best:r, total:t.n} : null;
      return r && typeof r.best === "number" && r.total ? {best:r.best, total:r.total} : null;
    });
  } catch(e){ return null; }
}"""

SCRIPT_THEMES = """<script id="ec-reperes">
/* Carnet vif (08.12.2026) : noms explicites des boutons de thème et bilan des thèmes réussis, sans toucher au moteur de la page */
(function(){
  var D = __DESC__;
  __LIRE__
  function bilan(app){
    if (!D || app.querySelector(".ec-bilan")) return;
    var tiles = app.querySelector(".tiles"); if (!tiles) return;
    var a = ecAvancement(D); if (!a) return;
    var ok = a.filter(function(x){ return x && x.best >= x.total; }).length, n = a.length;
    var box = document.createElement("section"); box.className = "ec-bilan"; box.setAttribute("aria-label", "Votre avancement");
    var b = document.createElement("b"); b.textContent = ok + (ok > 1 ? " thèmes réussis sur " : " thème réussi sur ") + n; box.appendChild(b);
    var s = document.createElement("div"); s.className = "ec-segs"; s.setAttribute("aria-hidden", "true");
    a.forEach(function(x){ var i = document.createElement("i"); if (x){ if (x.best >= x.total) i.className = "ok"; else { i.className = "part"; i.style.setProperty("--p", Math.round(100 * x.best / x.total) + "%"); } } s.appendChild(i); });
    box.appendChild(s);
    var p = document.createElement("small"); p.textContent = "Un thème est réussi quand toutes ses questions sont justes. Résultats gardés sur cet appareil."; box.appendChild(p);
    tiles.parentNode.insertBefore(box, tiles);
  }
  function noms(app){
    app.querySelectorAll(".tile").forEach(function(t){
      var h = t.querySelector("h2,h3"), b = t.querySelector("button");
      if (h && b && !b.hasAttribute("aria-label")) b.setAttribute("aria-label", b.textContent.trim() + " : " + h.textContent.trim());
    });
  }
  function go(){ var app = document.getElementById("app"); if (!app) return; var f = function(){ try { noms(app); bilan(app); } catch(e){} }; f(); new MutationObserver(f).observe(app, {childList:true}); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", go); else go();
})();
</script>
"""


def descripteur(t):
    """Où une révision à thèmes garde ses résultats (lecture seule). None si le format n'est pas reconnu."""
    m = re.search(r'STORE_KEY\s*=\s*"([^"]+)"', t)
    if not m:
        return None
    cle = m.group(1)
    if re.search(r"store\[t\.id\]\s*=\s*\{\s*best", t): mode = "racine"
    elif re.search(r"store\.th\[t\.id\]\s*=\s*\{\s*best", t): mode = "th"
    elif re.search(r"store\.best\[(?:t\.)?id\]\s*=", t): mode = "best"
    else: return None
    debut = t.find("THEMES")
    if debut < 0: return None
    fin_tableau = t.find("\n];", debut)
    t = t[:fin_tableau] if fin_tableau > 0 else t
    positions = [(x.start(), x.group(1), x.group(3), x.group(2)) for x in re.finditer(
        r'id:\s*"([^"]+)",\s*label:\s*"([^"]*)",\s*titre:\s*"([^"]+)"', t[debut:])]
    themes = []
    for i, (p, tid, titre, label) in enumerate(positions):
        if not label.startswith("Thème"): continue
        fin = positions[i + 1][0] if i + 1 < len(positions) else len(t) - debut
        bloc = t[debut + p: debut + fin]
        ex = bloc.find("exercices")
        n = len(re.findall(r'\btype:\s*"', bloc[ex:])) if ex >= 0 else 0
        themes.append({"id": tid, "titre": titre, "n": n})
    if not themes: return None
    return {"cle": cle, "mode": mode, "themes": themes}


def appliquer(t):
    """Renvoie (page transformée, nom de famille ou None, descripteur d'avancement ou None)."""
    premiere = re.search(r"<html\b[^>]*>", t, re.I)  # la première balise compte (certaines pages en ont deux)
    if premiere and not re.search(r"\blang=", premiere.group(0), re.I):
        t = re.sub(r"<html(?=[\s>])", '<html lang="fr"', t, count=1, flags=re.I)
    fam = famille(t)
    desc = descripteur(t) if fam == "revisions-a-themes" else None
    if not fam:
        # Pages uniques : seulement des corrections sûres
        sur = ""
        if '<div id="bar">' in t and 'id="fs"' in t:  # diaporama : la barre Précédent / Suivant / Plein écran dépassait à 320 px
            sur += "@media (max-width:360px){#bar{gap:6px!important}#bar button{padding-inline:9px!important}}\n"
        if "suivi-ec" in t:  # bouton de suivi : blanc sur orange (3,4:1) remplacé par l'encre du carnet (16:1)
            sur += ('.suivi-ec a{background:#16151C!important;color:#F7F4EE!important;border-radius:999px!important;'
                    'box-shadow:0 0 0 2px #F7F4EE;font-family:"Atkinson Hyperlegible Next",Arial,sans-serif!important}\n')
        if sur:
            k = t.lower().find("</head>")
            t = t[:k] + '<style id="ec-carnet">\n/* ===== Carnet vif, étape 6 (08.12.2026) : page unique, corrections sûres ===== */\n' + sur + "</style>\n" + t[k:]
        return t, None, None
    table = FAMILLES[fam][1]
    css = ("/* ===== Carnet vif, étape 6 (08.12.2026) : couleurs du carnet pour la famille « " + fam + " » ===== */\n"
           "html:root{" + _bloc(table, CLAIR) + "}\n"
           "@media (prefers-color-scheme:dark){html:root:not([data-theme=\"light\"]){" + _bloc(table, SOMBRE) + "}}\n"
           "html:root[data-theme=\"dark\"]{" + _bloc(table, SOMBRE) + "}\n"
           "body h1,body h2{font-family:\"Bricolage Grotesque\",\"Atkinson Hyperlegible Next\",system-ui,sans-serif;letter-spacing:-.015em}\n"
           ":focus-visible{outline-color:var(--ec-focus)}\n"
           ".suivi-ec a{background:var(--ec-action)!important;color:var(--ec-sur-action)!important;border-radius:999px!important;font-family:\"Atkinson Hyperlegible Next\",Arial,sans-serif!important}\n")
    sels = _blanc_sur_action(t, table)
    if sels:
        css += ",".join(sels) + "{color:var(--ec-sur-action)!important}\n"
    if fam == "revisions-a-themes" and 'class: "topbar"' in t:
        css += CSS_THEMES
    bloc = '<style id="ec-carnet">\n' + css + "</style>\n"
    if desc:
        bloc += SCRIPT_THEMES.replace("__DESC__", json.dumps(desc, ensure_ascii=False).replace("</", "<\\/")).replace("__LIRE__", LIRE_AVANCEMENT_JS)
    # En fin de <head> quand il existe, sinon avant <body>
    k = t.lower().find("</head>")
    if k < 0:
        m = re.search(r"<body[^>]*>", t, re.I)
        k = m.start() if m else 0
    return t[:k] + bloc + t[k:], fam, desc
