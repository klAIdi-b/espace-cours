"""Contrôle de qualité des questions à choix (14.12.2026). Signale, sans bloquer, les questions à relire.

    python outils/qualite_questions.py           bilan détaillé
    (lancé aussi par construire.py, qui n'affiche que le résumé)

Défauts recherchés
1. Alternative annoncée. L'énoncé commence par « X ou Y ? » mais propose d'autres réponses, qui sont éliminées d'office.
2. Consigne avant la situation. « Question ? « situation » » se lit mal. Écrire la situation d'abord, la question ensuite.
3. Bonne réponse devinable. Elle est nettement plus longue et plus détaillée que toutes les autres.
4. Réponse fourre-tout ou en double. « Toutes ces réponses », « Aucune de ces réponses », deux options identiques.
5. Tiret cadratin dans un texte destiné aux élèves.
"""
import re, sys, unicodedata
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
RESSOURCES = RACINE / "src" / "ressources"
CHAINE = r'"(?:[^"\\]|\\.)*"'
Q = re.compile(r'(?:"q"|\bq)\s*:\s*(' + CHAINE + ')')
OPTS = re.compile(r'(?:"(?:opts|options|choix|o)"|\b(?:opts|options|choix|o))\s*:\s*\[((?:\s*' + CHAINE + r'\s*,?)+)\]')
REP = re.compile(r'(?:"(?:a|answer|bonne|bon)"|\b(?:a|answer|bonne|bon))\s*:\s*(\d+)\b')


def texte(s):
    s = s[1:-1]
    return re.sub(r'\\(.)', lambda m: {"n": " ", "t": " "}.get(m.group(1), m.group(1)), s)


def norm(s):
    s = s.replace("\u2212", "-")  # le signe moins compte : « 25 % » et « −25 % » sont différents
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip(" .?!»«\"'’")


def questions(t):
    """Questions à choix trouvées dans une page : (énoncé, options, indice de la bonne réponse ou None)."""
    for m in Q.finditer(t):
        q = texte(m.group(1))
        fen = t[m.end(): m.end() + 1500]
        suivante = Q.search(fen)
        if suivante: fen = fen[: suivante.start()]
        o = OPTS.search(fen)
        if not o: continue
        opts = [texte(x) for x in re.findall(CHAINE, o.group(1))]
        r = REP.search(fen)
        bonne = int(r.group(1)) if r and int(r.group(1)) < len(opts) else None
        if "choix" in o.group(0) and not r: bonne = 0  # révisions espacées, la première est la bonne
        yield q, opts, bonne


def defauts(q, opts, bonne):
    d = []
    m = re.match(r"^\s*((?:[^\s?«.]+\s?){1,5}?)\s+ou\s+((?:[^\s?«.]+\s?){1,5}?)\s*\?\s*(?:«|$)", q)
    if m and len(opts) > 2:
        a, b = norm(m.group(1)), norm(m.group(2))
        if any(not (norm(o).startswith(a) or norm(o).startswith(b) or a.endswith(norm(o)) or b.endswith(norm(o))) for o in opts):
            d.append("alternative annoncée (« X ou Y ? » avec d'autres réponses)")
    if re.search(r"\?\s*«", q):
        d.append("consigne avant la situation, écrire la situation d'abord")
    if bonne is not None and len(opts) >= 3:
        L = [len(o) for o in opts]; autres = [L[i] for i in range(len(L)) if i != bonne]
        if L[bonne] >= 1.7 * max(autres) and L[bonne] - max(autres) >= 25:
            d.append("bonne réponse nettement plus longue que les autres")
    if len({norm(o) for o in opts}) < len(opts) and not any('"' in o or "=" in o for o in opts):
        d.append("deux réponses identiques")
    if any(re.search(r"\b(toutes? (ces|les) r[ée]ponses|aucune (de ces|des) r[ée]ponses)\b", o, re.I) for o in opts):
        d.append("réponse fourre-tout")
    if any("—" in s for s in [q] + opts):
        d.append("tiret cadratin")
    return d


def bilan(bavard=False):
    trouves = []
    for f in sorted(RESSOURCES.glob("*.html")):
        t = f.read_text(encoding="utf8")
        for q, opts, bonne in questions(t):
            for d in defauts(q, opts, bonne):
                trouves.append((f.name, d, q))
    if bavard:
        for f, d, q in trouves: print(f"{f} | {d} | {q[:110]}")
    return trouves


def resume():
    t = bilan()
    if not t:
        print("Qualité des questions : aucun défaut repéré.")
    else:
        print(f"Qualité des questions : {len(t)} question(s) à relire. Détail avec  python outils/qualite_questions.py")
        for f, d, q in t[:5]: print(f"  {f} | {d} | {q[:90]}")
    return t


if __name__ == "__main__":
    t = bilan(bavard=True)
    print(f"\n{len(t)} question(s) à relire." if t else "Aucun défaut repéré.")
