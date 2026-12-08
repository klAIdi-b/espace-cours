"""Ajoute une ressource à Espace cours (page HTML + entrée dans le contenu).

Exemple
    python outils/ajouter_ressource.py --fichier ~/Téléchargements/quiz-bilan.html \
        --cours cfc-comptabilite --chapitre c1 --titre "Quiz, le bilan" --type quiz

--chapitre   identifiant d'un chapitre existant du cours, ou --nouveau-chapitre "Titre"
--type       cours, entrainement, ticket, quiz, revision, remediation, document, lien, video
--artefact   lien claude.ai de la même ressource, si elle existe aussi comme artefact
--nom        nom du fichier (sans .html), sinon tiré du titre
Les options --duree, --note, --objectif (nouveau chapitre) et --code (nouveau chapitre) sont facultatives.
Ensuite lancer python outils/construire.py
"""
import argparse, json, re, shutil, sys, time, unicodedata
from datetime import date, datetime, timezone
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SITE = RACINE / "src" / "donnees" / "site.json"
TYPES = {"cours", "entrainement", "ticket", "quiz", "revision", "remediation", "document", "lien", "video"}


def slug(t):
    t = unicodedata.normalize("NFD", t.lower().replace("’", "'"))
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:60] or "ressource"


def stop(msg):
    print("ERREUR :", msg); sys.exit(1)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--fichier", required=True)
    a.add_argument("--cours", required=True)
    g = a.add_mutually_exclusive_group(required=True)
    g.add_argument("--chapitre")
    g.add_argument("--nouveau-chapitre")
    a.add_argument("--titre", required=True)
    a.add_argument("--type", required=True, choices=sorted(TYPES))
    a.add_argument("--nom"); a.add_argument("--artefact"); a.add_argument("--duree"); a.add_argument("--note")
    a.add_argument("--objectif"); a.add_argument("--code")
    x = a.parse_args()

    src = Path(x.fichier).expanduser()
    if not src.is_file(): stop(f"fichier introuvable : {src}")
    data = json.loads(SITE.read_text(encoding="utf8"))
    cours = next((c for f in data["filieres"] for c in f["cours"] if c["id"] == x.cours), None)
    if not cours: stop(f"cours inconnu : {x.cours}. Cours existants : " + ", ".join(c["id"] for f in data["filieres"] for c in f["cours"]))

    if x.chapitre:
        ch = next((c for c in cours["chapitres"] if c["id"] == x.chapitre), None)
        if not ch: stop(f"chapitre inconnu : {x.chapitre}. Chapitres : " + ", ".join(f'{c["id"]} ({c["titre"]})' for c in cours["chapitres"]))
    else:
        ids = {c["id"] for c in cours["chapitres"]}
        n = 1
        while f"c{n}" in ids: n += 1
        ch = {"id": f"c{n}", "titre": x.nouveau_chapitre, "resume": "", "visible": True, "ressources": []}
        if x.objectif: ch["objectif"] = x.objectif
        if x.code: ch["code"] = x.code
        # avant le chapitre « Corrections en vidéo » et les chapitres réservés à l'enseignant
        pos = next((i for i, c in enumerate(cours["chapitres"]) if c["id"] in ("corrections-video", "kahoot-enseignant")), len(cours["chapitres"]))
        cours["chapitres"].insert(pos, ch)

    nom = x.nom or slug(x.titre)
    dest = RACINE / "src" / "ressources" / f"{nom}.html"
    if dest.exists() and dest.resolve() != src.resolve(): stop(f"une page porte déjà ce nom : {dest.name}. Choisir --nom")
    if dest.resolve() != src.resolve(): shutil.copy(src, dest)

    r = {"id": "r" + format(int(time.time() * 1000), "x")[-8:], "titre": x.titre, "type": x.type,
         "url": f"ressources/{nom}.html", "date": date.today().strftime("%d.%m.%Y")}
    if x.artefact: r["artefact"] = x.artefact
    if x.duree: r["duree"] = x.duree
    if x.note: r["note"] = x.note
    ch["ressources"].append(r)

    data["site"]["maj"] = r["date"]
    data.setdefault("journal", []).append({"quand": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"),
                                           "resume": f"1 ressource ajoutée ({x.titre})"})
    data["journal"] = data["journal"][-40:]
    SITE.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf8")
    print(f"Ajouté : {x.titre} -> {cours['titre']} / {ch['titre']} (ressources/{nom}.html)")


if __name__ == "__main__":
    main()
