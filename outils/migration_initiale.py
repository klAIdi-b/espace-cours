"""Migration initiale (8.12.2026), à ne lancer qu'une fois.

Part du portail et des pages récupérés sur claude.ai (dossier sources/) et crée
src/portail.html, src/donnees/site.json et src/ressources/*.html.
Conservé pour mémoire : la suite du travail se fait dans src/.
"""
import json, re, unicodedata, shutil
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SOURCES = RACINE / "sources"
SRC = RACINE / "src"
EXCLUS = {"7cm6THQkHe7xCzbPEPxpsH"}  # Œconomia, site à part, reste sur claude.ai


def slug(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    return t[:60] or "ressource"


def main():
    portail = (SOURCES / "portail_artefact.html").read_text(encoding="utf8")
    debut = '<script type="application/json" id="site-data">'
    i = portail.index(debut) + len(debut)
    j = portail.index("</script>", i)
    data = json.loads(portail[i:j])

    # Correspondance identifiant claude.ai -> nom de fichier lisible
    noms, pris = {}, set()
    for ligne in (SOURCES / "correspondance.tsv").read_text(encoding="utf8").splitlines():
        rid, _slug, _contrat, titre = ligne.split("\t")
        if rid in EXCLUS:
            continue
        base = slug(titre.replace("’", "'"))
        nom, n = base, 2
        while nom in pris:
            nom, n = f"{base}-{n}", n + 1
        pris.add(nom)
        noms[rid] = nom

    (SRC / "ressources").mkdir(parents=True, exist_ok=True)
    for rid, nom in noms.items():
        shutil.copy(SOURCES / "artefacts" / f"{rid}.html", SRC / "ressources" / f"{nom}.html")

    # Liens du contenu : la page locale devient le lien principal, l'artefact est gardé à côté
    motif = re.compile(r"^https://claude\.ai/artifact/([A-Za-z0-9]+)(#.*)?$")
    for f in data["filieres"]:
        for c in f["cours"]:
            for ch in c["chapitres"]:
                for r in ch["ressources"]:
                    for cle, cle_art in (("url", "artefact"), ("exemple", "exempleArtefact")):
                        m = motif.match(r.get(cle, "") or "")
                        if m and m.group(1) in noms:
                            r[cle_art] = r[cle]
                            r[cle] = f"ressources/{noms[m.group(1)]}.html" + (m.group(2) or "")

    (SRC / "donnees").mkdir(parents=True, exist_ok=True)
    (SRC / "donnees" / "site.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf8")
    (SRC / "donnees" / "correspondance.json").write_text(json.dumps(noms, ensure_ascii=False, indent=1), encoding="utf8")

    # Gabarit du portail : contenu remplacé par une marque, liens locaux acceptés
    gabarit = portail[:i] + "__SITE_DATA__" + portail[j:]
    ancien = 'return /^https?:\\/\\//i.test(u) || u.indexOf("/_blob/") === 0 ? u : "";'
    assert ancien in gabarit, "fonction lienSur introuvable"
    gabarit = gabarit.replace(ancien, 'return /^https?:\\/\\//i.test(u) || u.indexOf("/_blob/") === 0 || /^ressources\\/[a-z0-9-]+\\.html(#[A-Za-z0-9_-]*)?$/.test(u) ? u : "";')
    ancien_lien = 'var LIEN_SITE = "https://claude.ai/artifact/542eKy7LRPhmpUcr5BKpQd";'
    assert ancien_lien in gabarit
    gabarit = gabarit.replace(ancien_lien, 'var LIEN_SITE = "__LIEN_SITE__";')
    (SRC / "portail.html").write_text(gabarit, encoding="utf8")

    # Deux corrections propres à la version GitHub (même origine pour toutes les pages)
    p = SRC / "ressources" / f"{noms['6sbVJnZQ2SLuQyi8PtCNei']}.html"
    t = p.read_text(encoding="utf8")
    assert t.count('"dc-eval1-entrainement-v1"') == 1
    p.write_text(t.replace('"dc-eval1-entrainement-v1"', '"dc-eval1-entrainement-environnement-v1"'), encoding="utf8")
    p = SRC / "ressources" / f"{noms['XCU3PRqR66D4Sg1UXApviv']}.html"
    t = p.read_text(encoding="utf8")
    assert t.count('"https://claude.ai/artifact/XCU3PRqR66D4Sg1UXApviv"') == 1
    p.write_text(t.replace('"https://claude.ai/artifact/XCU3PRqR66D4Sg1UXApviv"', f'"__BASE__ressources/{noms["XCU3PRqR66D4Sg1UXApviv"]}.html"'), encoding="utf8")

    print(len(noms), "ressources migrées")


if __name__ == "__main__":
    main()
