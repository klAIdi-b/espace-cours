"""Mode maîtrise (13.12.2026) : génère les pages maitrise-*.html et vérifie les fichiers de questions.

    python outils/maitrise.py              vérifie puis génère (lancé aussi par construire.py)
    python outils/maitrise.py --verifier   vérifie seulement, ne génère rien

Un moteur commun          src/maitrise/moteur.html
Un fichier par chapitre   src/maitrise/chapitres/<nom>.json   (format décrit dans src/maitrise/FORMAT.md)
Page produite             src/ressources/maitrise-<nom>.html  (GÉNÉRÉE, ne pas la modifier à la main)
Clé d'enregistrement      maitrise-<nom>:v1                   (ne jamais renommer un fichier de chapitre déjà publié)
"""
import json, re, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
DOSSIER = RACINE / "src" / "maitrise"
MOTEUR = DOSSIER / "moteur.html"
CHAPITRES = DOSSIER / "chapitres"
RESSOURCES = RACINE / "src" / "ressources"
NOM = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
ENTETE = "<!-- GÉNÉRÉ par outils/maitrise.py à partir de src/maitrise/moteur.html et de src/maitrise/chapitres/{nom}.json. Ne pas modifier cette page à la main. -->\n"


def textes_eleve(d):
    """Tous les textes que l'élève lit, avec l'endroit où ils se trouvent."""
    yield "titre", d.get("titre", "")
    cas = d.get("cas_final") or {}
    if cas.get("texte"): yield "cas_final.texte", cas["texte"]
    for c in d.get("competences", []):
        yield f"compétence {c.get('id')}, nom", c.get("nom", "")
        for i, t in enumerate(c.get("rappel", [])): yield f"compétence {c.get('id')}, rappel {i + 1}", t
        le = c.get("lecon") or {}
        o = f"compétence {c.get('id')}, leçon"
        if le.get("objectif"): yield f"{o}, objectif", le["objectif"]
        for i, t in enumerate(le.get("points", [])): yield f"{o}, point {i + 1}", t
        ex = le.get("exemple") or {}
        if ex.get("situation"): yield f"{o}, exemple", ex["situation"]
        for i, t in enumerate(ex.get("etapes", [])): yield f"{o}, étape {i + 1}", t
        g = le.get("guide") or {}
        for cle in ("q", "e", "h"):
            if g.get(cle): yield f"{o}, question guidée {cle}", g[cle]
        for i, t in enumerate(g.get("a", [])): yield f"{o}, question guidée réponse {i + 1}", t
    for q in d.get("questions", []) + cas.get("questions", []):
        o = f"question {q.get('id')}"
        for cle in ("q", "e", "h"):
            if q.get(cle): yield f"{o}, {cle}", q[cle]
        for i, t in enumerate(q.get("a", [])): yield f"{o}, réponse {i + 1}", t
        for k, t in (q.get("w") or {}).items(): yield f"{o}, pourquoi {k}", t
        for t in q.get("opts", []): yield f"{o}, option", t
        for it in q.get("items", []): yield f"{o}, élément", it[0] if it else ""


def verifier_chapitre(chemin):
    """Renvoie (erreurs, avertissements) pour un fichier de chapitre."""
    err, av = [], []
    nom = chemin.stem
    if not NOM.match(nom): err.append(f"nom de fichier « {chemin.name} » : lettres minuscules sans accent, chiffres et tirets seulement")
    try:
        d = json.loads(chemin.read_text(encoding="utf8"))
    except json.JSONDecodeError as e:
        return [f"le fichier n'est pas un JSON valide (ligne {e.lineno}, colonne {e.colno}) : {e.msg}"], av
    for cle in ("titre", "classe", "competences", "questions"):
        if not d.get(cle): err.append(f"champ obligatoire manquant ou vide : « {cle} »")
    if err: return err, av
    cfg = d.get("config") or {}
    for k, v in cfg.items():
        if k not in ("cible", "focus", "parFocus", "revisions", "ok2", "ok3"): av.append(f"réglage inconnu dans config : « {k} » (ignoré)")
        elif not isinstance(v, int) or v < 1: err.append(f"config, « {k} » doit être un nombre entier positif")
    if "cible" in cfg and not 1 <= cfg["cible"] <= 4: err.append("config, « cible » doit être entre 1 et 4 (le niveau 5 se valide à l'oral)")
    comps = {}
    for c in d["competences"]:
        cid = c.get("id")
        if not cid: err.append("une compétence n'a pas d'« id »"); continue
        if cid in comps: err.append(f"compétence « {cid} » en double")
        comps[cid] = c
        if not c.get("nom"): err.append(f"compétence « {cid} » sans « nom »")
        if not c.get("rappel"): err.append(f"compétence « {cid} » sans « rappel » (affiché après deux erreurs de suite)")
    # Carte des notions (26.12.2026) : prérequis et leçons, facultatifs
    for cid, c in comps.items():
        for p in c.get("pre", []):
            if p not in comps: err.append(f"compétence « {cid} » : prérequis « {p} » inconnu")
            if p == cid: err.append(f"compétence « {cid} » : elle ne peut pas être son propre prérequis")
        le = c.get("lecon")
        if le is not None:
            if not le.get("objectif"): err.append(f"compétence « {cid} », leçon sans « objectif »")
            if not 2 <= len(le.get("points", [])) <= 4: err.append(f"compétence « {cid} », leçon : de 2 à 4 « points »")
            ex = le.get("exemple") or {}
            if not ex.get("situation") or not ex.get("etapes"): err.append(f"compétence « {cid} », leçon : « exemple » avec « situation » et « etapes »")
            g = le.get("guide") or {}
            if not (g.get("id") and g.get("q") and len(g.get("a", [])) >= 2 and g.get("e") and g.get("h")):
                err.append(f"compétence « {cid} », leçon : « guide » avec id, q, a (la première est la bonne), e et h")
    if any(c.get("pre") for c in comps.values()):
        etat = {}
        def cycle(x):
            if etat.get(x) == 1: return True
            if etat.get(x) == 2: return False
            etat[x] = 1
            r = any(cycle(p) for p in comps[x].get("pre", []) if p in comps)
            etat[x] = 2; return r
        if any(cycle(x) for x in comps): err.append("prérequis en boucle, une notion finit par dépendre d'elle-même")
        if not any(not c.get("pre") for c in comps.values()): err.append("au moins une compétence doit être sans prérequis")
    cas = d.get("cas_final") or {}
    ids = set((c.get("lecon") or {}).get("guide", {}).get("id") for c in comps.values()) - {None}
    for q in d["questions"] + cas.get("questions", []):
        qid = q.get("id") or "?"
        o = f"question « {qid} »"
        if qid in ids: err.append(f"{o} en double")
        ids.add(qid)
        if q.get("c") not in comps: err.append(f"{o} : compétence « {q.get('c')} » inconnue")
        if q.get("k") not in ("b", "t"): err.append(f"{o} : « k » doit valoir \"b\" (base) ou \"t\" (transfert)")
        if not q.get("q"): err.append(f"{o} : énoncé « q » manquant")
        if not q.get("e"): err.append(f"{o} : explication « e » manquante")
        if q.get("type") == "m":
            opts, items = q.get("opts") or [], q.get("items") or []
            if len(opts) < 2: err.append(f"{o} : au moins deux options dans « opts »")
            if len(items) < 2: err.append(f"{o} : au moins deux éléments dans « items »")
            for it in items:
                if not (isinstance(it, list) and len(it) == 2 and isinstance(it[1], int) and 0 <= it[1] < len(opts)):
                    err.append(f"{o} : élément mal formé ou réponse hors des options, {it}")
        elif q.get("type") not in (None, "choix"):
            err.append(f"{o} : type « {q.get('type')} » inconnu (rien pour un choix simple, \"m\" pour un classement)")
        else:
            a = q.get("a") or []
            if len(a) < 2: err.append(f"{o} : au moins deux réponses dans « a » (la première est la bonne)")
            if len(set(a)) != len(a): err.append(f"{o} : deux réponses identiques")
            for k in (q.get("w") or {}):
                if not (str(k).isdigit() and 1 <= int(k) < len(a)): err.append(f"{o} : « w » vise la réponse {k}, qui n'existe pas ou est la bonne")
    for cid in comps:
        diag = [q for q in d["questions"] if q.get("c") == cid and q.get("d")]
        if not diag: err.append(f"compétence « {cid} » : aucune question de diagnostic (\"d\": 1)")
        if len(diag) > 1: av.append(f"compétence « {cid} » : {len(diag)} questions de diagnostic, seule la première sert")
        n = len([q for q in d["questions"] if q.get("c") == cid])
        if n < 6: av.append(f"compétence « {cid} » : {n} questions seulement, 8 conseillées pour varier les séances")
        if cas and not any(q.get("c") == cid and q.get("k") == "t" for q in d["questions"]):
            err.append(f"compétence « {cid} » : aucune question de transfert (\"k\": \"t\"), nécessaire à l'évaluation finale")
    if cas and (not cas.get("texte") or not cas.get("questions")): err.append("cas_final : « texte » et « questions » sont nécessaires")
    if not cas: av.append("pas de cas_final : l'évaluation finale restera indisponible")
    # Qualité des questions à choix (14.12.2026), mêmes règles que outils/qualite_questions.py
    import qualite_questions as qq
    guides = [dict((c.get("lecon") or {}).get("guide"), c=c["id"]) for c in d["competences"] if (c.get("lecon") or {}).get("guide")]
    for q in d["questions"] + cas.get("questions", []) + guides:
        if q.get("type") != "m" and q.get("a"):
            for defaut in qq.defauts(q.get("q", ""), q["a"], 0):
                av.append(f"question « {q.get('id')} » : {defaut}")
    for ou, t in textes_eleve(d):
        if "—" in t or "–" in t: err.append(f"{ou} : tiret cadratin ou demi-cadratin interdit")
        if re.search(r"\s:|:\s", t): av.append(f"{ou} : deux-points dans « {t[:60]} »")
    return err, av


def page(chemin, moteur):
    d = json.loads(chemin.read_text(encoding="utf8"))
    nom = chemin.stem
    donnees = json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    t = (moteur.replace("__DONNEES__", donnees).replace("__CLE__", f"maitrise-{nom}:v1")
         .replace("__TITRE__", d["titre"]).replace("__CLASSE__", d["classe"]))
    return t.replace("<!DOCTYPE html>\n", "<!DOCTYPE html>\n" + ENTETE.format(nom=nom), 1)


def executer(generer=True, bavard=True):
    """Vérifie tous les chapitres, puis génère leurs pages. Renvoie la liste des pages produites ; s'arrête en cas d'erreur."""
    fichiers = sorted(CHAPITRES.glob("*.json")) if CHAPITRES.is_dir() else []
    if not fichiers: return []
    moteur = MOTEUR.read_text(encoding="utf8")
    for marque in ("__DONNEES__", "__CLE__", "__TITRE__", "__CLASSE__"):
        if marque not in moteur: print(f"ERREUR mode maîtrise : la marque {marque} manque dans src/maitrise/moteur.html"); sys.exit(1)
    bloque, produites = False, []
    for f in fichiers:
        err, av = verifier_chapitre(f)
        for m in err: print(f"ERREUR mode maîtrise, {f.name} : {m}")
        if bavard:
            for m in av: print(f"Attention mode maîtrise, {f.name} : {m}")
        if err: bloque = True; continue
        if generer:
            dest = RESSOURCES / f"maitrise-{f.stem}.html"
            t = page(f, moteur)
            if not dest.exists() or dest.read_text(encoding="utf8") != t: dest.write_text(t, encoding="utf8")
            produites.append(dest.name)
    if bloque: print("Mode maîtrise : corrigez les erreurs ci-dessus, rien n'a été construit."); sys.exit(1)
    if bavard: print(f"Mode maîtrise : {len(fichiers)} chapitre(s) vérifié(s)" + (f", pages à jour ({', '.join(produites)})" if generer else ""))
    return produites


if __name__ == "__main__":
    executer(generer="--verifier" not in sys.argv)
