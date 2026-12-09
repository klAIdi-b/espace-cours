"""Filet de sécurité avant publication (étape 12, 09.12.2026).

    python outils/verifier.py          relance les contrôles sur docs/ déjà construit
    python outils/construire.py        construit, puis lance ces mêmes contrôles

Affiche « Tout est bon, vous pouvez publier » ou la liste précise de ce qui bloque, page par page.
Code de sortie 1 s'il y a un blocage (docs/ reste construit pour qu'on puisse regarder).
Python standard uniquement : rien à installer.

La liste de référence (outils/reference_publication.json) garde les pages publiées, les identifiants
de cours et les clés d'enregistrement des élèves. Une page, un cours ou une clé qui disparaît bloque.
Un ajout est permis : il est inscrit dans la référence et signalé.
"""
import json, re, subprocess, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
LOCAL = re.compile(r"^ressources/([a-z0-9-]+)\.html(#[A-Za-z0-9_-]*)?$")
TRACEURS = re.compile(r"google-analytics\.com|googletagmanager\.com|\bgtag\(|matomo|plausible\.io|hotjar|clarity\.ms|connect\.facebook\.net|\bfbq\(|mixpanel|cdn\.segment\.com|umami\.is|stats\.wp\.com|doubleclick\.net", re.I)
SUIVI = re.compile(r"[?&](utm_[a-z]+|fbclid|gclid|mc_eid|mc_cid|igshid|_hsenc)=", re.I)


class Bilan:
    def __init__(self):
        self.bloquants, self.avertissements, self.notes = [], [], []

    def bloque(self, sujet, detail): self.bloquants.append((sujet, detail))
    def avertit(self, sujet, detail): self.avertissements.append((sujet, detail))
    def note(self, texte): self.notes.append(texte)


def _lire(p):
    return p.read_text(encoding="utf8", errors="replace")


def _json(p, b, nom):
    try:
        return json.loads(_lire(p))
    except FileNotFoundError:
        b.bloque(nom, "fichier introuvable")
    except ValueError as e:
        b.bloque(nom, f"le fichier n'est pas un JSON valide (ligne {getattr(e, 'lineno', '?')})")
    return None


def _site_data(index):
    m = re.search(r'<script type="application/json" id="site-data">(.*?)</script>', index, re.S)
    if not m: return None
    try:
        return json.loads(m.group(1).replace("<\\/", "</"))
    except ValueError:
        return None


def _sans_scripts(t):
    return re.sub(r"<script\b[^>]*>.*?</script>", "", t, flags=re.S | re.I)


def _git_head(chemin):
    try:
        r = subprocess.run(["git", "-c", "safe.directory=*", "show", "HEAD:" + chemin], cwd=RACINE, capture_output=True, timeout=20)
        return r.stdout if r.returncode == 0 else None
    except Exception:
        return None


# ---------- clés d'enregistrement ----------
def cles_de(t):
    """Clés localStorage citées par une page (heuristique prudente : littéraux passés à getItem/setItem,
    constantes de type KEY/CLE/STORE, chaînes au format …-v1 / …:v1 / ….v1, clés rev_<code> des révisions à thèmes)."""
    k = set()
    for m in re.finditer(r"""(?:localStorage|sessionStorage)\.(?:getItem|setItem|removeItem)\(\s*(["'`])([^"'`]{2,80})\1""", t):
        k.add(m.group(2))
    for m in re.finditer(r"""\b[A-Z_]*(?:KEY|CLE|STORE|STOCKAGE)[A-Z_0-9]*\s*=\s*(["'])([^"'\s]{2,80})\1(?!\s*\+)""", t):
        k.add(m.group(2))
    for m in re.finditer(r"""["']([a-z0-9]+(?:[-_][a-z0-9]+)*(?:[-:.](?:[a-z0-9]+[-:.])*)v\d+)["']""", t):
        k.add(m.group(1))
    if re.search(r"""['"]rev_['"]\s*\+\s*D\.code""", t):
        for code in set(re.findall(r'"code"\s*:\s*"([A-Za-z0-9_]+)"', t)):
            k.add("rev_" + code)
            for s in re.findall(r"""KEY\s*\+\s*['"](_[a-z]+)['"]""", t): k.add("rev_" + code + s)
    return sorted(x for x in k if not x.endswith((".html", ".js", ".css", ".png", ".woff2")) and "/" not in x)


# ---------- contrôles ----------
def controler(racine=RACINE, maj_reference=True):
    b = Bilan()
    docs, src, outils = racine / "docs", racine / "src", racine / "outils"
    config = _json(outils / "config.json", b, "outils/config.json")
    data = _json(src / "donnees" / "site.json", b, "src/donnees/site.json")
    if not (docs / "index.html").exists():
        b.bloque("docs/", "le site n'est pas construit : lancez python outils/construire.py")
        return b
    if data is None or config is None:
        return b
    index = _lire(docs / "index.html")
    pages = sorted(p.stem for p in (docs / "ressources").glob("*.html"))
    textes = {f"ressources/{n}.html": _lire(docs / "ressources" / f"{n}.html") for n in pages}
    tous = dict(textes); tous["index.html"] = index
    for n in ("hors-connexion.html", "sw.js"):
        if (docs / n).exists(): tous[n] = _lire(docs / n)

    # 1. Contenu caché
    cache_titres, cache_urls, nb_cache = set(), set(), 0
    for f in data["filieres"]:
        for c in f["cours"]:
            for ch in c.get("chapitres", []):
                vide_corr = ch.get("id") == "corrections-video" and not ch.get("ressources")
                if c.get("archive") or not ch.get("visible") or vide_corr:
                    nb_cache += 1
                    if not vide_corr and len(ch.get("titre", "")) >= 6: cache_titres.add(ch["titre"])
                    for r in ch.get("ressources", []):
                        if len(r.get("titre", "")) >= 6: cache_titres.add(r["titre"])
                        for cle in ("url", "exemple"):
                            u = r.get(cle) or ""
                            if u and not LOCAL.match(u): cache_urls.add(u)
    publie = _site_data(index)
    if publie is None:
        b.bloque("Portail (docs/index.html)", "les données du site sont absentes ou illisibles")
    else:
        for f in publie.get("filieres", []):
            for c in f.get("cours", []):
                for ch in c.get("chapitres", []):
                    if c.get("archive"): b.bloque("Contenu caché", f"le cours archivé « {c.get('titre')} » publie encore le chapitre « {ch.get('titre')} »")
                    elif not ch.get("visible"): b.bloque("Contenu caché", f"le chapitre caché « {ch.get('titre')} » ({c.get('titre')}) est publié dans le portail")
                    elif ch.get("id") == "corrections-video" and not ch.get("ressources"): b.bloque("Contenu caché", f"le chapitre vide « Corrections en vidéo » ({c.get('titre')}) est publié")
    for nom, t in tous.items():
        for u in cache_urls:
            if u in t: b.bloque("Contenu caché", f"{nom} contient le lien caché {u[:70]}")
        for ti in cache_titres:
            if json.dumps(ti, ensure_ascii=False)[1:-1] in t or ti in t:
                b.bloque("Contenu caché", f"{nom} contient le titre caché « {ti} »")
    if re.search(r"kahoot[.]it", index, re.I): b.bloque("Contenu caché", "docs/index.html contient encore un lien vers un quiz Kahoot (réservé à l'enseignant)")

    # 2. Adresses et 3. clés : liste de référence
    ref_p = outils / "reference_publication.json"
    ref = json.loads(_lire(ref_p)) if ref_p.exists() else None
    cours_ids = sorted(c["id"] for f in data["filieres"] for c in f["cours"])
    cles = {nom: cles_de(t) for nom, t in tous.items() if nom.endswith(".html") and nom != "hors-connexion.html"}
    cles_enseignant = sorted({k for l in cles.values() for k in l if re.search(r"prof|enseignant", k)})
    if ref is None:
        ref = {"_explication": "Liste de référence du filet de sécurité (outils/verifier.py). Une page, un cours ou une clé qui disparaît bloque la publication. Un ajout y est inscrit automatiquement. Ne retirer une ligne qu'avec l'accord de Le K, après une redirection ou une migration.",
               "pages": pages, "cours": cours_ids, "cles": {n: l for n, l in sorted(cles.items())}, "cles_enseignant": cles_enseignant,
               "externes_a_la_demande": {}}
        b.note("Liste de référence créée (outils/reference_publication.json).")
        change = True
    else:
        change = False
        for p in ref.get("pages", []):
            if p not in pages: b.bloque("Adresse disparue", f"la page publiée ressources/{p}.html n'existe plus (renommée ou supprimée) : les liens postés dans Classroom seraient cassés")
        for c in ref.get("cours", []):
            if c not in cours_ids: b.bloque("Adresse disparue", f"l'identifiant de cours « {c} » n'existe plus : les liens #{c} seraient cassés")
        nouvelles = [p for p in pages if p not in ref["pages"]]
        for p in nouvelles: b.note(f"Nouvelle page ressources/{p}.html, ajoutée à la référence."); ref["pages"].append(p); change = True
        for c in cours_ids:
            if c not in ref["cours"]: b.note(f"Nouveau cours « {c} », ajouté à la référence."); ref["cours"].append(c); change = True
        for nom, l in ref.get("cles", {}).items():
            if nom not in cles: continue  # page disparue : déjà signalée plus haut
            for k in l:
                if k not in cles[nom]: b.bloque("Clé d'enregistrement", f"{nom} n'utilise plus la clé « {k} » : la progression déjà enregistrée par les élèves serait perdue (renommage sans migration ?)")
        for nom, l in cles.items():
            anciennes = ref["cles"].get(nom)
            for k in l:
                if anciennes is None or k not in anciennes:
                    connue = any(k in v for v in ref["cles"].values())
                    if not connue:
                        b.avertit("Nouvelle clé d'enregistrement", f"{nom} : « {k} ». Vérifiez qu'elle est propre à la page (préfixée par son nom) et qu'elle n'écrase aucune clé existante.")
                    ref["cles"].setdefault(nom, []).append(k); change = True
        for k in cles_enseignant:
            if k not in ref.get("cles_enseignant", []): ref.setdefault("cles_enseignant", []).append(k); change = True
    if change and maj_reference:
        for n in ref["cles"]: ref["cles"][n] = sorted(set(ref["cles"][n]))
        ref["pages"], ref["cours"] = sorted(set(ref["pages"])), sorted(set(ref["cours"]))
        ref_p.write_text(json.dumps(ref, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
    for k in ref.get("cles_enseignant", []):
        if k in index: b.bloque("Contenu caché", f"la clé de l'enseignant « {k} » apparaît dans le portail (recherche ou transfert de progression)")

    # 4. Liens internes et barre de retour
    for f in data["filieres"]:
        for c in f["cours"]:
            for ch in c.get("chapitres", []):
                for r in ch.get("ressources", []):
                    for cle in ("url", "exemple"):
                        m = LOCAL.match(r.get(cle) or "")
                        if m and m.group(1) not in pages:
                            b.bloque("Lien cassé", f"« {r.get('titre')} » ({c['id']}) mène à {r[cle]}, page introuvable dans docs/")
    for u in sorted(set(re.findall(r"ressources/([a-z0-9-]+)\.html", index))):
        if u not in pages: b.bloque("Lien cassé", f"le portail cite ressources/{u}.html, page introuvable")
    for n, t in textes.items():
        if 'id="ec-retour"' not in t: b.bloque("Barre de retour", f"{n} n'a pas la barre de retour")

    # 5. Domaines externes, traceurs, paramètres de suivi
    a_la_demande = ref.get("externes_a_la_demande", {})
    for nom, t in tous.items():
        balisage = _sans_scripts(t) if nom.endswith(".html") else ""
        if nom.endswith(".html"):  # balises <script src=…> du document lui-même (pas celles écrites dans une chaîne de code)
            for m in re.finditer(r"<script\b([^>]*)>.*?</script>", t, re.S | re.I):
                s = re.search(r"""\bsrc\s*=\s*["']?(?:https?:)?//([^/"'\s>]+)""", m.group(1), re.I)
                if s: b.bloque("Domaine externe", f"{nom} charge un script depuis {s.group(1)} à l'ouverture de la page : l'adresse de l'élève part chez un tiers")
        for m in re.finditer(r"""<(script|link|img|iframe|audio|video|source|embed|object)\b[^>]*?\b(?:src|href|data|srcset)\s*=\s*["']?(https?:)?//([^/"'\s>]+)""", balisage, re.I):
            if m.group(1).lower() == "link" and not re.search(r"""rel\s*=\s*["']?(stylesheet|preload|preconnect|icon|manifest|modulepreload|prefetch|apple-touch-icon)""", m.group(0), re.I):
                continue
            b.bloque("Domaine externe", f"{nom} charge un fichier depuis {m.group(3)} ({m.group(1).lower()}) : l'adresse de l'élève part chez un tiers")
        for m in re.finditer(r"""(?:url\(\s*["']?|@import\s+["']?)https?://([^/"')\s]+)""", t, re.I):
            b.bloque("Domaine externe", f"{nom} charge un style ou une police depuis {m.group(1)}")
        for m in re.finditer(r"""<script\b[^>]*>(.*?)</script>""", t, re.S | re.I) if nom.endswith(".html") else [re.match(r"(?s)(.*)", t)]:
            js = m.group(1)
            for d in set(re.findall(r"""(?:fetch|import|importScripts|sendBeacon|new\s+Worker|new\s+EventSource|new\s+WebSocket)\s*\(\s*["'`](?:https?:|wss?:)?//([^/"'`]+)""", js)):
                b.bloque("Domaine externe", f"{nom} contacte {d} au chargement ou en arrière-plan")
            for d in set(re.findall(r"""["'`]https?://([^/"'`\s]+)/[^"'`\s]*\.(?:js|css|woff2?|mjs)(?:\?[^"'`\s]*)?["'`]""", js)) | \
                     set(re.findall(r"""href=\\?["']https?://(fonts\.(?:googleapis|gstatic)\.com)""", js)):
                if nom in a_la_demande.get(d, []): continue
                b.avertit("Domaine externe à la demande", f"{nom} peut charger un fichier depuis {d} quand on utilise une fonction précise. Si c'est voulu, ajoutez « {nom} » sous « {d} » dans externes_a_la_demande de outils/reference_publication.json.")
        for tr in sorted(set(m.group(0) for m in TRACEURS.finditer(t))):
            b.bloque("Traceur", f"{nom} contient « {tr} »")
        for m in SUIVI.finditer(t):
            b.bloque("Lien de suivi", f"{nom} contient un lien avec le paramètre de suivi « {m.group(1)} »")
    if SUIVI.search(json.dumps(data, ensure_ascii=False)): b.bloque("Lien de suivi", "src/donnees/site.json contient un lien avec un paramètre de suivi (utm_, fbclid…)")

    # 6. Langue et titre
    for nom, t in tous.items():
        if not nom.endswith(".html"): continue
        m = re.search(r"<html\b[^>]*>", t, re.I)
        if not m or not re.search(r"""\blang\s*=\s*["']?fr""", m.group(0), re.I): b.bloque("Langue", f"{nom} ne déclare pas lang=\"fr\"")
        m = re.search(r"<title>(.*?)</title>", t, re.S | re.I)
        if not m or not m.group(1).strip(): b.bloque("Titre de page", f"{nom} n'a pas de titre")

    # 7. Artefact
    art = racine / "artefact" / "index.html"
    if not art.exists() or art.stat().st_size < 1000: b.bloque("Artefact", "artefact/index.html n'est pas construit")
    elif "__SITE_DATA__" in _lire(art): b.bloque("Artefact", "artefact/index.html contient encore la marque __SITE_DATA__")
    pa = src / "portail_artefact.html"
    if pa.exists():
        h = _git_head("src/portail_artefact.html")
        if h is None: b.note("Gabarit de l'artefact : comparaison avec la dernière version enregistrée impossible (git indisponible).")
        elif h.replace(b"\r\n", b"\n") != pa.read_bytes().replace(b"\r\n", b"\n"):
            b.avertit("Artefact", "src/portail_artefact.html a changé depuis la dernière publication. Il est figé : vérifiez que c'est voulu.")

    # 8. Application installable
    if config.get("application") is True:
        man = _json(docs / "manifest.webmanifest", b, "docs/manifest.webmanifest")
        if man:
            if man.get("scope") != "./" or man.get("start_url") != "./":
                b.bloque("Application", "le manifeste doit avoir start_url et scope « ./ » (portée /espace-cours/)")
            for ic in man.get("icons", []):
                if not (docs / ic.get("src", "")).exists(): b.bloque("Application", f"icône manquante : {ic.get('src')}")
        for n in ("sw.js", "hors-connexion.html"):
            if not (docs / n).exists(): b.bloque("Application", f"docs/{n} manquant")
        v1 = re.search(r'window\.EC_VERSION = "([^"]+)"', index); v2 = re.search(r'const VERSION = "([^"]+)"', tous.get("sw.js", ""))
        if not v1 or not v2 or v1.group(1) != v2.group(1):
            b.bloque("Application", "la version du service worker ne correspond pas à la construction (le cache pourrait servir une vieille version)")
        if 'rel="manifest"' not in index: b.bloque("Application", "le portail ne déclare pas le manifeste")
        for n, t in textes.items():
            if 'register("../sw.js"' not in t: b.bloque("Application", f"{n} n'inscrit pas le service worker (pas de lecture hors connexion)")
    else:
        if "unregister" not in tous.get("sw.js", ""): b.bloque("Application", "l'interrupteur est sur false mais docs/sw.js ne désinscrit pas l'application")
        if 'rel="manifest"' in index or (docs / "manifest.webmanifest").exists(): b.bloque("Application", "l'interrupteur est sur false mais le manifeste est encore publié")

    # 9. Corrigés et versions enseignant (heuristique)
    for p in list(src.rglob("*")) + list(docs.rglob("*")):
        if p.is_file() and re.search(r"corrig|solution|enseignant|teacher|bar[eè]me|answer|r[eé]ponses", p.name, re.I):
            b.avertit("Corrigé ?", f"{p.relative_to(racine).as_posix()} : le nom fait penser à un corrigé ou une version enseignant. Le dépôt est public.")
    for nom, t in textes.items():
        if re.search(r"version\s+(?:de\s+l['’])?enseignant|corrigé\s+(?:complet|enseignant|officiel)|ne pas distribuer", _sans_scripts(t), re.I):
            b.avertit("Corrigé ?", f"{nom} contient une mention de corrigé ou de version enseignant")

    # 10. Tiret cadratin
    def visibles(o, ch=""):
        if isinstance(o, dict):
            for k, v in o.items(): yield from visibles(v, ch + "/" + str(k))
        elif isinstance(o, list):
            for i, v in enumerate(o): yield from visibles(v, ch + f"[{i}]")
        elif isinstance(o, str) and "\u2014" in o: yield ch
    for ch in visibles(data):
        b.avertit("Tiret cadratin", f"src/donnees/site.json, {ch}")
    for i, l in enumerate(_lire(src / "portail.html").splitlines(), 1):
        if "\u2014" in l and not l.strip().startswith(("/*", "//", "*")): b.avertit("Tiret cadratin", f"src/portail.html, ligne {i}")

    b.note(f"Contrôlé : portail, {len(pages)} ressources, {len(cours_ids)} cours, {sum(len(v) for v in cles.values())} clés d'enregistrement, {nb_cache} chapitres cachés.")
    return b


def afficher(b):
    try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception: pass
    print()
    print("=" * 64)
    print("CONTRÔLES AVANT PUBLICATION")
    print("=" * 64)
    if b.bloquants:
        print(f"\nÀ CORRIGER AVANT DE PUBLIER ({len(b.bloquants)}) :")
        for s, d in b.bloquants: print(f"  - [{s}] {d}")
    if b.avertissements:
        print(f"\nÀ VÉRIFIER, sans bloquer ({len(b.avertissements)}) :")
        for s, d in b.avertissements: print(f"  - [{s}] {d}")
    if b.notes:
        print()
        for n in b.notes: print("  " + n)
    print()
    if b.bloquants: print("NE PAS PUBLIER : corrigez les points ci-dessus, puis relancez python outils/construire.py.")
    elif b.avertissements: print("Rien ne bloque. Jetez un œil aux points à vérifier, puis vous pouvez publier.")
    else: print("Tout est bon, vous pouvez publier.")
    print("=" * 64)


def main():
    b = controler()
    afficher(b)
    sys.exit(1 if b.bloquants else 0)


if __name__ == "__main__":
    main()
