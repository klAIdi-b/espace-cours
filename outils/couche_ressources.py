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

# Identité Geist, étape 6 (10.12.2026) : palette de la charte (voir DESIGN.md). Fond clair, surfaces blanches,
# boutons noirs (clairs en sombre), réussite en vert lisible. Remplace la palette « Carnet vif ».
CLAIR = dict(fond="#F5F2EC", surface="#FFFFFF", surface2="#EAE5DC", encre="#111014", doux="#5E5966",
             trait="#DDD7CC", action="#111014", action_fonce="#3F3A47", sur_action="#FFFFFF",
             ok="#0F7A57", ok_pale="#DDF5E6", ko="#B3261E", ko_pale="#FCE8E6", focus="#111014")
SOMBRE = dict(fond="#121016", surface="#1C1A22", surface2="#26232D", encre="#F3F0EA", doux="#ADA8B8",
              trait="#34303C", action="#F3F0EA", action_fonce="#CBC6D4", sur_action="#121016",
              ok="#5FE3B2", ok_pale="#173A27", ko="#F2A099", ko_pale="#3A1F1D", focus="#F3F0EA")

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

# Pages uniques (étape 8, 08.12.2026) : même principe, une table par page. Une valeur est un rôle du carnet
# ou un couple (clair, sombre) de valeurs fixes. Les couleurs qui portent un sens (courbes d'offre et de demande,
# stock et acheteurs, couleurs de réponse du quiz) ne sont pas touchées.
PAGES_UNIQUES = {
    "page:biens-rarete-et-prix": ({"--stock", "--buyer"}, {
        "--bg": "fond", "--surface": "surface", "--ink": "encre", "--muted": "doux", "--line": "trait",
        "--navy": "action", "--orange": "action", "--sky": "surface2",
        "--ok": "ok", "--okbg": "ok_pale", "--ko": "ko", "--kobg": "ko_pale"}),
    "page:offre-demande-et-prix": ({"--demand", "--supply"}, {
        "--bg": "fond", "--surface": "surface", "--ink": "encre", "--muted": "doux", "--line": "trait",
        "--soft": "surface2", "--light": "surface2", "--navy": "action", "--orange": "action", "--btn-ink": "sur_action",
        "--good": "ok", "--good-bg": "ok_pale", "--bad": "ko", "--bad-bg": "ko_pale"}),
    "page:histoire-economique": ({"--orange-ink", "--good-bg", "--tint"}, {
        "--bg": "fond", "--surface": "surface", "--ink": "encre", "--muted": "doux", "--line": "trait",
        "--orange": "action", "--orange-ink": "encre", "--navy": "action", "--sky": "surface2", "--tint": "surface2",
        "--good": "ok", "--good-bg": "ok_pale", "--bad": "ko", "--bad-bg": "ko_pale"}),
    "page:planifier-un-petit-evenement": ({"--paper", "--on-fill", "--peach"}, {
        # diaporama : les grands bandeaux bleus deviennent papier, jamais un aplat vif
        "--bg": "fond", "--paper": "surface", "--ink": "encre", "--muted": "doux", "--line": "trait",
        "--blue": "surface2", "--on-fill": "encre", "--blue-ink": "encre", "--orange": "action", "--orange-ink": "encre",
        "--sky": "surface2", "--sky-2": "surface2", "--peach": "surface2"}),
    "page:revisions-espacees": ({"--blue-soft", "--rule", "--ko-soft"}, {
        "--bg": "fond", "--surface": "surface", "--ink": "encre", "--muted": "doux", "--line": "trait", "--rule": "trait",
        "--blue": "action", "--blue-ink": "sur_action", "--blue-soft": "surface2", "--orange": "action", "--orange-ink": "encre",
        "--ok": "ok", "--ok-soft": "ok_pale", "--ko": "ko", "--ko-soft": "ko_pale"}),
    "page:revision-donnees-et-securite": ({"--bandeau", "--bouton", "--vert-tc"}, {
        "--fond": "fond", "--surface": "surface", "--surface-2": "surface2", "--blanc": "surface", "--noir": "encre",
        "--gris": "doux", "--gris-clair": "surface2", "--orange": "action", "--orange-survol": "action_fonce",
        "--orange-fonce": "encre", "--orange-tc": "surface2", "--bleu": "encre", "--bleu-moyen": "action",
        "--bleu-clair": "surface2", "--bleu-tc": "surface2", "--bandeau": "action", "--bandeau-texte2": "sur_action",
        "--bouton": "action", "--bouton-survol": "action_fonce", "--vert": "ok", "--vert-plein": "ok", "--vert-tc": "ok_pale",
        # ces variables se citaient elles-mêmes en clair (donc sans valeur) : elles en reçoivent une
        "--jaune": ("#7A5300", "#F0C870"), "--jaune-tc": ("#FBF0D9", "#3A2F14"), "--jaune-texte": ("#7A5300", "#F0C870"),
        "--surligne": ("#FFF1B8", "#45380F"), "--surligne-bord": ("#B8922E", "#B8922E"),
        "--ombre": ("rgba(22,21,28,.10)", "rgba(0,0,0,.45)")}),
    "page:fiscalab": ({"--orange-pale", "--bleu-pale", "--jaune-pale"}, {
        "--fond": "fond", "--blanc": "surface", "--texte": "encre", "--texte-doux": "doux", "--bord": "trait",
        "--orange": "action", "--orange-fonce": "action_fonce", "--orange-pale": "surface2",
        "--bleu": "action", "--bleu-fonce": "action_fonce", "--bleu-clair": "surface2", "--bleu-pale": "surface2",
        "--vert": "ok", "--vert-pale": "ok_pale", "--rouge": "ko", "--rouge-pale": "ko_pale"}),
}
SANS_SOMBRE = {"page:fiscalab"}
SANS_GEIST = {"page:fiscalab"}  # Fiscalab garde sa propre ambiance (toujours claire), seule la barre commune change
# Retouches propres à une page, là où un texte change de fond avec la nouvelle palette
RETOUCHES = {
    "page:planifier-un-petit-evenement": ".qbadge{color:var(--ec-sur-action)!important}.band .school{color:var(--ec-titre)!important}",
    # titres en encre, pas en couleur d'action (citron en sombre)
    "page:biens-rarete-et-prix": "body h1,body h2,body h3{color:var(--ec-titre)!important}",
    "page:offre-demande-et-prix": "body h1,body h2,body h3{color:var(--ec-titre)!important}",
    "page:histoire-economique": "body h1,body h2,body h3{color:var(--ec-titre)!important}",
}  # pas de thème sombre dans la page : elle reste claire
# quiz-cg1-a-cg3 : quiz de projection, sombre seulement, couleurs de réponse porteuses de sens : laissé tel quel.
ROLES_FORTS = {"action", "action_fonce"}  # rôles qui servent de fond aux boutons
BLANC = re.compile(r"^\s*(#fff|#ffffff|white)\s*(!important)?\s*$", re.I)


def famille(t):
    noms = set()
    for b in re.findall(r":root[^{]*\{([^}]*)\}", t):
        noms |= set(re.findall(r"(--[\w-]+)\s*:", b))
    for nom, (signature, _) in list(PAGES_UNIQUES.items()) + list(FAMILLES.items()):
        if signature <= noms:
            return nom
    return None


def table_de(fam):
    return (PAGES_UNIQUES.get(fam) or FAMILLES[fam])[1]


def _bloc(table, theme):
    k = 1 if theme is SOMBRE else 0
    val = lambda r: r[k] if isinstance(r, tuple) else theme[r]
    return ";".join(f"{v}:{val(r)}" for v, r in table.items()) + \
        f";--ec-sur-action:{theme['sur_action']};--ec-action:{theme['action']};--ec-focus:{theme['focus']};--ec-titre:{theme['encre']}" \
        f";--ec-bande:{theme['fond']};--ec-trait:{theme['trait']}"


# Identité Geist, étape 6 (10.12.2026) : un bandeau d'en-tête posé sur la couleur d'action (noir avec la nouvelle palette)
# devient clair ; les boutons d'action deviennent des pilules.
ROLES_SOMBRES = {"action", "action_fonce", "encre"}
EN_TETE = re.compile(r"^\s*(header|\.site-head|\.head|\.header|\.topbar|\.bandeau|\.banner|\.entete|\.en-tete|#top|\.top)\s*$", re.I)
BOUTON = re.compile(r"(^|[\s.,>#])(button|\.btn|\.bt|\.cta|\.go|\.primary|\.bouton)\b", re.I)


def _regles(t):
    for css in re.findall(r"<style[^>]*>(.*?)</style>", t, re.S | re.I):
        css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
        for sel, corps in re.findall(r"([^{}@]+)\{([^{}]*)\}", css):
            decl = dict((q.strip().lower(), v.strip()) for q, v in re.findall(r"([\w-]+)\s*:\s*([^;]+)", corps))
            yield sel.strip(), decl


def _identite_geist(t, table):
    sombres = {v for v, r in table.items() if isinstance(r, str) and r in ROLES_SOMBRES}
    fortes = {v for v, r in table.items() if isinstance(r, str) and r in ROLES_FORTS}
    tetes, boutons = [], []
    for sel, decl in _regles(t):
        fond = decl.get("background") or decl.get("background-color") or ""
        for s in sel.split(","):
            s = s.strip()
            if EN_TETE.match(s) and any(f"var({v})" in fond for v in sombres) and s not in tetes:
                tetes.append(s)
            elif BOUTON.search(s) and any(f"var({v})" in fond for v in fortes) and ":" not in s and s not in boutons:
                boutons.append(s)
    css = ""
    if tetes:
        css += (",".join(tetes) + "{background:var(--ec-bande)!important;color:var(--ec-titre)!important;border-bottom:1px solid var(--ec-trait)}\n"
                + ",".join(s + " :is(h1,h2,h3,p,span,small,div,a)" for s in tetes) + "{color:inherit!important;opacity:1!important}\n"
                + ",".join(s + " button" for s in tetes) + "{color:var(--ec-titre)!important;background:transparent!important;border-color:var(--ec-trait-champ,#8A8495)!important;border-radius:999px!important}\n")
    if boutons:
        css += ",".join(boutons) + "{border-radius:999px!important}\n"
    return css


def _blanc_sur_action(t, table):
    """Sélecteurs dont le texte est blanc en dur sur un fond de couleur d'action : ce texte prend --ec-sur-action."""
    fortes = {v for v, r in table.items() if isinstance(r, str) and r in ROLES_FORTS}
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
#app .progress>div{background:#2FD39A;box-shadow:inset 0 0 0 1.5px #111014;border-radius:99px}
#app .btn{border-radius:999px;min-height:48px}
@media (max-width:620px){#app .stage .actions{position:sticky;bottom:0;z-index:4;background:var(--surface);padding:10px 0;margin-bottom:-10px}}
.ec-bilan{display:grid;gap:8px;margin:0 0 16px;padding:14px 16px;border-radius:18px;background:var(--surface);border:1.5px solid var(--line)}
.ec-bilan b{font-size:1.1rem;color:var(--ink)}
.ec-bilan .ec-segs{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:6px}
.ec-bilan .ec-segs i{height:10px;border-radius:99px;background:var(--soft);box-shadow:inset 0 0 0 1px var(--muted)}
.ec-bilan .ec-segs i.ok{background:#2FD39A;box-shadow:inset 0 0 0 1.5px #111014}
.ec-bilan .ec-segs i.part{background:linear-gradient(90deg,#2FD39A var(--p),var(--soft) 0);box-shadow:inset 0 0 0 1.5px #111014}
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


# Étape 8 (08.12.2026) : pendant une série, liste des étapes et pistes juste / faux, comme maquette-exercice.html.
# Rien n'est lu ni écrit dans l'enregistrement : le script regarde seulement ce que la page affiche
# (« Question N sur M », encadré .feedback.ok ou .ko). Aucune ligne des pages n'est modifiée.
_OK_SVG = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Ccircle cx='12' cy='12' r='11' fill='%232FD39A' stroke='%23111014' stroke-width='2'/%3E%3Cpath d='m7 12.5 3.2 3.2L17 9' fill='none' stroke='%23111014' stroke-width='2.8' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E"
_KO_SVG = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Ccircle cx='12' cy='12' r='12' fill='%23B3261E'/%3E%3Cpath d='m8 8 8 8M16 8l-8 8' fill='none' stroke='%23FFFFFF' stroke-width='2.8' stroke-linecap='round'/%3E%3C/svg%3E"
CSS_SERIE = """
/* Série : juste et faux se distinguent par l'icône, le trait (plein ou tireté) et la luminosité, pas seulement la couleur */
#app .opt.is-ok,#app .row.is-ok,#app select.is-ok{border:2px solid var(--ink)!important;background:var(--ok-soft)!important}
#app .opt.is-ko,#app .row.is-ko,#app select.is-ko{border:2px dashed var(--ko)!important;background:var(--ko-soft)!important}
#app .opt.is-ok,#app .opt.is-ko{position:relative;padding-right:46px!important}
#app .opt.is-ok::after,#app .opt.is-ko::after{content:"";position:absolute;right:12px;top:50%;width:24px;height:24px;margin-top:-12px;background:url("__OK__") center/contain no-repeat}
#app .opt.is-ko::after{background-image:url("__KO__")}
#app .feedback.ok,#app .feedback.ko{border-left-width:6px}
#app .feedback.ok{border-left-color:var(--ink)}
#app .feedback.ko{border-left-style:solid;border-left-color:var(--ko)}
#app .feedback.ok strong,#app .feedback.ko strong{display:flex;align-items:center;gap:8px}
#app .feedback.ok strong::before,#app .feedback.ko strong::before{content:"";flex:none;width:22px;height:22px;background:url("__OK__") center/contain no-repeat}
#app .feedback.ko strong::before{background-image:url("__KO__")}
.ec-fil{flex-basis:100%;display:grid;gap:8px;margin:2px 0 0}
#app>.ec-fil{margin:0 0 12px}
.ec-etapes{display:flex;flex-wrap:wrap;gap:6px;list-style:none;margin:0;padding:0;font-size:13.5px;font-weight:700}
.ec-etapes li{display:flex;align-items:center;gap:6px;padding:2px 10px 2px 4px;border-radius:999px;color:var(--muted)}
.ec-etapes .n{width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font-size:12px;box-shadow:inset 0 0 0 1.5px currentColor}
.ec-etapes li[aria-current="step"]{background:var(--primary);color:var(--primary-ink)}
.ec-etapes li.passe{color:var(--ink)}
.ec-etapes li.passe .n{background:#2FD39A;color:#111014;box-shadow:inset 0 0 0 1.5px #111014}
.ec-pistes{display:flex;gap:4px;align-items:center}
.ec-pistes i{flex:1;height:10px;border-radius:99px;background:var(--soft);box-shadow:inset 0 0 0 1px var(--muted)}
.ec-pistes i.ok{background:#2FD39A;box-shadow:inset 0 0 0 1.5px #111014}
.ec-pistes i.ko{background:repeating-linear-gradient(135deg,var(--ko) 0 3px,transparent 3px 6px);box-shadow:inset 0 0 0 1.5px var(--ko)}
.ec-pistes i.ici{height:14px}
.ec-pistes i.ici:not(.ok):not(.ko){background:var(--ink);box-shadow:none}
.ec-compte{margin:0;font-size:14px;color:var(--muted)}
.ec-compte b{color:var(--ink)}
@media (max-height:700px){.ec-etapes{display:none}}
""".replace("__OK__", _OK_SVG).replace("__KO__", _KO_SVG)

SCRIPT_SERIE = r"""<script id="ec-serie">
/* Carnet vif, étape 8 (08.12.2026) : étapes du thème et pistes juste / faux pendant une série. Lecture de l'affichage seulement. */
(function(){
  var RAPPEL = __RAPPEL__, marques = [], total = 0, dernier = 0, phasePrec = -1, cle = "";
  var COCHE = '<svg viewBox="0 0 24 24" width="12" height="12" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  function maj(app){
    var stage = app.querySelector(".stage"), step = stage && stage.querySelector(".step"), tx = step ? step.textContent : "";
    var m = /Question\s+(\d+)\s+sur\s+(\d+)/.exec(tx), guidee = /Question guidée/.test(tx);
    var phase = (m || guidee) ? 1 : /^\s*Rappel/i.test(tx) ? 0 : app.querySelector(".tiles") ? -1 : total ? 2 : -1;
    if (phase === 0 || phase === -1){ marques = []; total = 0; dernier = 0; }
    if (m){
      var n = +m[1], t = +m[2];
      if (t !== total || (n === 1 && dernier !== 1) || phasePrec === 2){ marques = []; total = t; }
      dernier = n;
      var fb = stage.querySelector(".feedback.ok,.feedback.ko");
      if (fb && !guidee) marques[n - 1] = fb.classList.contains("ok");
    }
    phasePrec = phase;
    var ancien = app.querySelector(".ec-fil");
    if (phase === -1 || (phase === 0 && !RAPPEL)){ if (ancien) ancien.remove(); cle = ""; return; }
    var ici = m ? +m[1] - 1 : -1;
    var k = phase + "|" + ici + "|" + total + "|" + marques.map(function(x){ return x === true ? 1 : x === false ? 0 : "-"; }).join("");
    if (ancien && k === cle) return;
    cle = k; if (ancien) ancien.remove();
    var fil = document.createElement("div"); fil.className = "ec-fil";
    var noms = RAPPEL ? ["Rappel", "Exercices", "Résultat"] : ["Exercices", "Résultat"], cour = RAPPEL ? phase : phase - 1;
    var ol = document.createElement("ol"); ol.className = "ec-etapes"; ol.setAttribute("aria-label", "Étapes du thème");
    noms.forEach(function(nm, i){
      var li = document.createElement("li"); if (i < cour) li.className = "passe"; if (i === cour) li.setAttribute("aria-current", "step");
      li.innerHTML = '<span class="n" aria-hidden="true">' + (i < cour ? COCHE : (i + 1)) + "</span>";
      li.appendChild(document.createTextNode(nm + (i < cour ? "" : "")));
      if (i < cour){ var s = document.createElement("span"); s.style.cssText = "position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)"; s.textContent = ", fait"; li.appendChild(s); }
      ol.appendChild(li);
    });
    fil.appendChild(ol);
    if (total && phase >= 1){
      var p = document.createElement("div"); p.className = "ec-pistes"; p.setAttribute("aria-hidden", "true");
      for (var i = 0; i < total; i++){ var e = document.createElement("i"); e.className = (marques[i] === true ? "ok" : marques[i] === false ? "ko" : "") + (i === ici ? " ici" : ""); p.appendChild(e); }
      fil.appendChild(p);
      var j = marques.filter(function(x){ return x === true; }).length, f = marques.filter(function(x){ return x === false; }).length;
      var c = document.createElement("p"); c.className = "ec-compte";
      c.innerHTML = "<b>" + j + (j > 1 ? " justes" : " juste") + "</b>, " + f + " à revoir";
      fil.appendChild(c);
    }
    var tb = app.querySelector(".topbar");
    if (tb) tb.appendChild(fil); else if (stage) stage.parentNode.insertBefore(fil, stage); else app.insertBefore(fil, app.firstChild);
  }
  function go(){
    var app = document.getElementById("app"); if (!app) return; var occupe = false;
    var f = function(){ if (occupe) return; occupe = true; try { maj(app); } catch(e){} occupe = false; };
    new MutationObserver(f).observe(app, {childList:true, subtree:true}); f();
  }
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


def descripteur_espacees(t):
    """Révisions compactes (répétition espacée) : où la page garde ses résultats, pour la page de cours (lecture seule).
    La page enregistre sous 'rev_' + code un objet {q: {id: {d: [jours réussis], ...}}} ; une question est acquise
    après trois jours réussis. Le thème « plus » ne compte pas, comme dans la page."""
    m = re.search(r"var D=(\{.*?\});\s*\n", t, re.S)
    if not m or "var KEY='rev_'+D.code" not in t:
        return None
    try:
        D = json.loads(m.group(1))
    except ValueError:
        return None
    themes = [{"titre": th.get("name", ""), "ids": [q["id"] for q in th.get("qs", [])]} for th in D.get("themes", [])]
    autres = [q["id"] for k in ("mix", "reprise") for q in D.get(k, [])]
    if autres:
        themes.append({"titre": "Mélanges et reprises", "ids": autres})
    if not themes or not D.get("code"):
        return None
    return {"cle": "rev_" + D["code"], "mode": "espacee", "themes": themes}


def appliquer(t):
    """Renvoie (page transformée, nom de famille ou None, descripteur d'avancement ou None)."""
    premiere = re.search(r"<html\b[^>]*>", t, re.I)  # la première balise compte (certaines pages en ont deux)
    if premiere and not re.search(r"\blang=", premiere.group(0), re.I):
        t = re.sub(r"<html(?=[\s>])", '<html lang="fr"', t, count=1, flags=re.I)
    fam = famille(t)
    desc = descripteur(t) if fam == "revisions-a-themes" else None
    sur = ""
    if '<div id="bar">' in t and 'id="fs"' in t:  # diaporama : la barre Précédent / Suivant / Plein écran dépassait à 320 px
        sur += "@media (max-width:360px){#bar{gap:6px!important}#bar button{padding-inline:9px!important}}\n"
    if not fam:
        if "suivi-ec" in t:  # bouton de suivi : blanc sur orange (3,4:1) remplacé par l'encre du carnet (16:1)
            sur += ('.suivi-ec a{background:#111014!important;color:#FFFFFF!important;border-radius:999px!important;'
                    'box-shadow:0 0 0 2px #F5F2EC;font-family:"Geist",Arial,sans-serif!important}\n')
        if sur:
            k = t.lower().find("</head>")
            t = t[:k] + '<style id="ec-carnet">\n/* ===== Carnet vif, étape 6 (08.12.2026) : page unique, corrections sûres ===== */\n' + sur + "</style>\n" + t[k:]
        return t, None, None
    table = table_de(fam)
    sombre = CLAIR if fam in SANS_SOMBRE else SOMBRE
    css = ("/* ===== Carnet vif, étape " + ("8" if fam.startswith("page:") else "6") + " (08.12.2026) : couleurs du carnet pour « " + fam + " » ===== */\n"
           "html:root{" + _bloc(table, CLAIR) + "}\n"
           "@media (prefers-color-scheme:dark){html:root:not([data-theme=\"light\"]){" + _bloc(table, sombre) + "}}\n"
           "html:root[data-theme=\"dark\"]{" + _bloc(table, sombre) + "}\n" + sur +
           "body h1,body h2{font-family:\"Geist\",system-ui,sans-serif;letter-spacing:-.02em}\n"
           ":focus-visible{outline-color:var(--ec-focus)}\n"
           ".suivi-ec a{background:var(--ec-action)!important;color:var(--ec-sur-action)!important;border-radius:999px!important;font-family:\"Geist\",Arial,sans-serif!important}\n")
    css += RETOUCHES.get(fam, "") + "\n"
    sels = _blanc_sur_action(t, table)
    if sels:
        css += ",".join(sels) + "{color:var(--ec-sur-action)!important}\n"
    if fam not in SANS_GEIST:
        css += _identite_geist(t, table)
    if fam == "revisions-a-themes" and 'class: "topbar"' in t:
        css += CSS_THEMES
    serie = fam == "revisions-a-themes" and re.search(r'"Question " \+', t) and 'id="app"' in t
    if serie:
        css += CSS_SERIE
    bloc = '<style id="ec-carnet">\n' + css + "</style>\n"
    if desc:
        bloc += SCRIPT_THEMES.replace("__DESC__", json.dumps(desc, ensure_ascii=False).replace("</", "<\\/")).replace("__LIRE__", LIRE_AVANCEMENT_JS)
    if serie:
        bloc += SCRIPT_SERIE.replace("__RAPPEL__", "true" if '"Rappel " +' in t else "false")
    # En fin de <head> quand il existe, sinon avant <body>
    k = t.lower().find("</head>")
    if k < 0:
        m = re.search(r"<body[^>]*>", t, re.I)
        k = m.start() if m else 0
    return t[:k] + bloc + t[k:], fam, desc


# ===== Carnet vif, étape 9 (09.12.2026) : corrections communes à toutes les ressources =====
# Rapports du 09.12.2026 (élève testeur, accessibilité). Rien n'est lu ni écrit dans l'enregistrement des pages :
# le script regarde seulement ce qui est affiché (questions, encadrés de correction, boutons, titres).
CSS_COMMUN = """
/* ===== Carnet vif, étape 9 (09.12.2026) : corrections communes ===== */
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important;scroll-behavior:auto!important}}  /* étape 11 : M7, toutes les pages */
:root{--ec-trait-champ:#8A8794}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--ec-trait-champ:#7E7C88}}
:root[data-theme="dark"]{--ec-trait-champ:#7E7C88}
/* Questions « Associer » coupées à droite sur téléphone : la grille ne s'élargit plus à la plus longue option */
.stage-body{grid-template-columns:minmax(0,1fr);min-width:0}
.stage-body>*{min-width:0;max-width:100%}
.stage-body *{overflow-wrap:break-word}
.rows{grid-template-columns:minmax(0,1fr)}.row,.row .lbl{min-width:0}
.stage select,.row select{max-width:100%;min-width:0;text-overflow:ellipsis}
/* Contours des champs lisibles (3:1 au moins), sauf quand ils montrent juste ou faux */
input:not([type]):not(.is-ok):not(.is-ko):not(.ok):not(.ko),input[type=text]:not(.is-ok):not(.is-ko):not(.ok):not(.ko),input[type=number]:not(.is-ok):not(.is-ko):not(.ok):not(.ko),input[type=search],input[type=email],select:not(.is-ok):not(.is-ko):not(.ok):not(.ko),textarea:not(.is-ok):not(.is-ko):not(.ok):not(.ko){border-color:var(--ec-trait-champ)!important}
/* Lignes d'environ 70 caractères au plus */
p{max-width:70ch}
/* Boutons de phase du cycle conjoncturel */
.zb[aria-pressed="true"]{box-shadow:inset 0 0 0 2.5px currentColor;font-weight:800}
.ec-vc{position:absolute!important;width:1px!important;height:1px!important;overflow:hidden!important;clip:rect(0 0 0 0)!important;white-space:nowrap!important;margin:-1px!important;padding:0!important;border:0!important}
"""

SCRIPT_COMMUN = r"""<script id="ec-commun">
/* Carnet vif, étape 9 (09.12.2026) : texte d'au moins 16 px, correction annoncée, focus gardé après une réponse,
   boutons nommés avec leur carte, niveaux de titres sans saut, choix sélectionné annoncé. Lecture de l'affichage seulement. */
(function(){
  var FB = ".fb,.feedback,.expl";
  var COMPACT = __COMPACT__;
  var region = null, dernierFb = null, clavier = 0, attente = 0;
  function zone(){
    if (region && region.isConnected) return region;
    region = document.createElement("div"); region.className = "ec-vc"; region.id = "ec-annonce";
    region.setAttribute("role", "status"); region.setAttribute("aria-live", "polite");
    document.body.appendChild(region); return region;
  }
  function annoncer(el){
    if (!el || el.closest("[aria-live],[role=status],[role=alert]")) { dernierFb = el; return; }
    var t = (el.textContent || "").replace(/\s+/g, " ").trim(); if (!t) return;
    dernierFb = el; var r = zone(); r.textContent = "";
    setTimeout(function(){ r.textContent = t.length > 400 ? t.slice(0, 400) + "…" : t; }, 60);
  }
  function visible(el){ return !!(el.offsetWidth || el.offsetHeight || el.getClientRects().length); }
  function agrandir(){
    var l = document.querySelectorAll("p,li,dd,td,th,label,blockquote,figcaption,.fb,.feedback,.expl,.hint,.muted,.mu,.ctx");
    for (var i = 0; i < l.length; i++){
      var e = l[i]; if (e.hasAttribute("data-ec-16") || e.closest("#ec-retour,svg,.slide,.deck,#ec-annonce")) continue;
      var fs = parseFloat(getComputedStyle(e).fontSize);
      if (fs && fs < 16 && (e.textContent || "").trim().length > 24){ e.style.setProperty("font-size", "16px"); e.setAttribute("data-ec-16", ""); }
    }
  }
  function niveaux(){
    var hs = document.querySelectorAll("h1,h2,h3,h4,h5,h6"), prec = 0;
    for (var i = 0; i < hs.length; i++){
      var e = hs[i]; if (e.closest("#ec-retour") || !visible(e)) continue;
      if (e.hasAttribute("data-ec-niv")){ e.removeAttribute("aria-level"); e.removeAttribute("data-ec-niv"); }
      var n = +e.tagName.charAt(1), v = Math.min(n, prec + 1);
      if (v !== n){ e.setAttribute("aria-level", String(v)); e.setAttribute("data-ec-niv", ""); }
      prec = v;
    }
  }
  function nommer(){
    var bs = document.querySelectorAll("button,a[href]"), par = {};
    for (var i = 0; i < bs.length; i++){
      var b = bs[i]; if (b.closest("#ec-retour") || !visible(b)) continue;
      if (b.hasAttribute("aria-label") && !b.hasAttribute("data-ec-nom")) continue;
      var t = (b.textContent || "").replace(/\s+/g, " ").trim(); if (!t || t.length > 40) continue;
      (par[t] = par[t] || []).push(b);
    }
    Object.keys(par).forEach(function(t){
      var l = par[t]; if (l.length < 2) return;
      l.forEach(function(b){
        var a = b.parentElement, nom = "";
        for (var k = 0; a && k < 5 && !nom; k++, a = a.parentElement){
          var hs = a.querySelectorAll("h2,h3,h4,h5,strong,b,.title,.t");
          for (var j = 0; j < hs.length; j++){ if (!hs[j].contains(b) && !b.contains(hs[j])){ nom = (hs[j].textContent || "").replace(/\s+/g, " ").trim(); break; } }
          if (nom){ var memes = 0; a.querySelectorAll("button,a[href]").forEach(function(x){ if ((x.textContent || "").replace(/\s+/g, " ").trim() === t) memes++; }); if (memes > 1) nom = ""; }
        }
        if (nom && nom !== t){ b.setAttribute("aria-label", t + " : " + nom.slice(0, 80)); b.setAttribute("data-ec-nom", ""); }
      });
    });
  }
  function choix(){
    if (!COMPACT) return;
    document.querySelectorAll("button.chip,button.opt").forEach(function(b){
      if (b.hasAttribute("aria-pressed") && !b.hasAttribute("data-ec-ap")) return;
      b.setAttribute("aria-pressed", b.classList.contains("sel") ? "true" : "false"); b.setAttribute("data-ec-ap", "");
    });
  }
  /* Étape 11 (09.12.2026) : étoiles des mini-jeux lues comme une image, point actif d'une suite de points annoncé */
  function etats(){
    Array.prototype.forEach.call(document.querySelectorAll("span.etoiles[aria-label]:not([role])"), function(s){ s.setAttribute("role", "img"); });
    Array.prototype.forEach.call(document.querySelectorAll(".dots .dot"), function(d){ if (d.classList.contains("on")) d.setAttribute("aria-current", "step"); else d.removeAttribute("aria-current"); });
  }
  function tout(){ attente = 0; try { agrandir(); niveaux(); nommer(); choix(); etats(); } catch(e){} }
  function plus_tard(){ if (!attente) attente = requestAnimationFrame(tout); }
  function observer(){
    tout();
    new MutationObserver(function(ms){
      ms.forEach(function(m){
        if (m.type === "childList") m.addedNodes.forEach(function(n){
          if (n.nodeType !== 1 || n.id === "ec-annonce") return;
          var f = n.matches(FB) ? n : n.querySelector(FB);
          if (f && !f.hidden && visible(f)) annoncer(f);
        });
        else if (m.attributeName === "hidden" && m.target.matches && m.target.matches(FB) && !m.target.hidden) annoncer(m.target);
      });
      plus_tard();
    }).observe(document.body, {childList:true, subtree:true, attributes:true, attributeFilter:["hidden","class"]});
  }
  /* Après « Valider » au clavier : si le bouton a disparu au nouveau rendu, le focus va à la correction, sinon au titre */
  document.addEventListener("click", function(e){
    if (e.detail !== 0 || !e.target.closest || !e.target.closest("button")) return;
    clavier = Date.now();
    setTimeout(function(){
      var a = document.activeElement; if (a && a !== document.body && a.isConnected) return;
      var cible = dernierFb && dernierFb.isConnected && visible(dernierFb) ? dernierFb : null;
      if (!cible){ var hs = document.querySelectorAll("#app h1,#app h2,#app h3,main h1,main h2,main h3,h1,h2"); for (var i = 0; i < hs.length; i++) if (visible(hs[i]) && !hs[i].closest("#ec-retour")){ cible = hs[i]; break; } }
      if (cible){ if (!cible.hasAttribute("tabindex")) cible.setAttribute("tabindex", "-1"); cible.focus({preventScroll:false}); }
    }, 120);
  }, true);
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", observer); else observer();
})();
</script>
"""


def _commun(t, fam):
    """Bloc commun de l'étape 9, ajouté à toutes les ressources."""
    css = CSS_COMMUN
    if "--c0:#E8601C" in t:  # quiz CG1 à CG3 (projection, sombre) : bouton « Question suivante » et champs lisibles
        css += ".btn:not(.sec){color:#16151C!important}.field input{border-color:#8FA8C2!important}\n"
        css += ".tile.t0{background:#C2410C}.tile.t1{background:#1F6FAE}.tile.t2{background:#1E7A70}\n"  # texte blanc des tuiles au moins 4,5:1
    if fam == "page:offre-demande-et-prix":  # points de navigation : cible de 24 px (étape 11)
        css += ".dots{gap:14px!important}.dot{position:relative}.dot::before{content:\"\";position:absolute;inset:-7px;border-radius:50%}\n"
    if fam == "page:planifier-un-petit-evenement":  # diaporama mis à l'échelle : rien ne dépasse quand la fenêtre rétrécit (étape 11)
        css += "#viewport{overflow:hidden}\n"
    if fam == "page:offre-demande-et-prix":  # juste ou faux aussi par un signe, pas seulement par la couleur
        css += ".opt.ok::after{content:\" \\2713  juste\";font-weight:800}.opt.ko::after{content:\" \\2717  faux\";font-weight:800}\n"
    return ('<style id="ec-commun-css">' + css + "</style>\n"
            + SCRIPT_COMMUN.replace("__COMPACT__", "true" if fam == "revisions-compactes" else "false"))


_appliquer_couleurs = appliquer


def appliquer(t):
    """Étape 9 : amorce des corrections fausses, puis couleurs (étapes 6 à 8), puis bloc commun."""
    # Une réponse fausse ne commence plus par « Bonne réponse, … » (formule validée par Le K le 09.12.2026)
    t = t.replace('text: "Bonne réponse, " +', 'text: "Faux. Réponse attendue : " +')
    t, fam, desc = _appliquer_couleurs(t)
    bloc = _commun(t, fam)
    k = t.lower().find("</head>")
    if k < 0:
        m = re.search(r"<body[^>]*>", t, re.I)
        k = m.start() if m else 0
    return t[:k] + bloc + t[k:], fam, desc
