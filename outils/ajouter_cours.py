"""Ajoute un cours (et, si besoin, une filière) à Espace cours.

Exemples
    python outils/ajouter_cours.py --filiere cfc --titre "Finances (B2)" --classe "2e CFC" \
        --description "Budget, crédit et épargne."
    python outils/ajouter_cours.py --nouvelle-filiere "Maturité professionnelle" --filiere maturite \
        --titre "Économie politique" --classe "1re MP" --description "Les grands mécanismes économiques."

--filiere            identifiant de la filière (prequalifiant, afp, cfc, maturite, ressources...)
--nouvelle-filiere   nom de la filière à créer, avec --filiere pour son identifiant et --detail facultatif
--id                 identifiant du cours, sinon tiré de la filière et du titre
--apres              identifiant du cours après lequel placer le nouveau, sinon à la fin des cours ordinaires
--matiere            couleur du cours (charte Geist, 10.12.2026) : economie, marketing, finances, numerique ou entreprise.
                     Sans --matiere, le cours prend la couleur par défaut (sable).
Le cours est créé sans chapitre. Ajouter ensuite ses ressources avec
    python outils/ajouter_ressource.py ... --cours <id> --nouveau-chapitre "<titre>"
"""
import argparse, json, re, sys, unicodedata
from datetime import date, datetime, timezone
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SITE = RACINE / "src" / "donnees" / "site.json"
MATIERES = ["economie", "marketing", "finances", "numerique", "entreprise"]  # couleurs de DESIGN.md


def slug(t):
    t = unicodedata.normalize("NFD", t.lower().replace("’", "'"))
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:40] or "cours"


def stop(msg):
    print("ERREUR :", msg); sys.exit(1)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--filiere", required=True)
    a.add_argument("--nouvelle-filiere"); a.add_argument("--detail")
    a.add_argument("--titre", required=True)
    a.add_argument("--classe", required=True)
    a.add_argument("--description", required=True)
    a.add_argument("--id"); a.add_argument("--apres")
    a.add_argument("--matiere", choices=MATIERES)
    x = a.parse_args()

    data = json.loads(SITE.read_text(encoding="utf8"))
    tous = {c["id"] for f in data["filieres"] for c in f["cours"]}
    fil = next((f for f in data["filieres"] if f["id"] == x.filiere), None)
    if x.nouvelle_filiere:
        if fil: stop(f"la filière {x.filiere} existe déjà")
        fil = {"id": x.filiere, "nom": x.nouvelle_filiere, "detail": x.detail or x.nouvelle_filiere, "cours": []}
        # avant « Ressources communes », qui reste la dernière filière
        pos = next((i for i, f in enumerate(data["filieres"]) if f["id"] == "ressources"), len(data["filieres"]))
        data["filieres"].insert(pos, fil)
    elif not fil:
        stop(f"filière inconnue : {x.filiere}. Filières : " + ", ".join(f["id"] for f in data["filieres"]))

    cid = x.id or f"{fil['id']}-{slug(x.titre)}"
    if cid in tous: stop(f"un cours porte déjà l'identifiant {cid}. Choisir --id")
    cours = {"id": cid, "titre": x.titre, "classe": x.classe, "description": x.description, "chapitres": []}
    if x.matiere: cours = {"id": cid, "titre": x.titre, "classe": x.classe, "matiere": x.matiere, "description": x.description, "chapitres": []}

    if x.apres:
        i = next((i for i, c in enumerate(fil["cours"]) if c["id"] == x.apres), None)
        if i is None: stop(f"cours introuvable dans la filière : {x.apres}")
        fil["cours"].insert(i + 1, cours)
    else:
        # après le dernier cours ordinaire, avant Au bureau, Mini-jeux, archives et révisions
        speciaux = lambda c: c.get("jeux") or c.get("bureau") or c.get("archive") or c["id"].endswith("-revisions")
        i = max((k for k, c in enumerate(fil["cours"]) if not speciaux(c)), default=-1)
        fil["cours"].insert(i + 1, cours)

    # Une filière « en attendant » qui reçoit son premier cours n'affiche plus les cours d'attente
    if fil.get("enAttendant"): print("Note : la filière affichait des cours d'autres filières en attendant. Retirer « enAttendant » quand elle a assez de contenu.")

    aujourd_hui = date.today().strftime("%d.%m.%Y")
    data["site"]["maj"] = aujourd_hui
    data.setdefault("journal", []).append({"quand": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"),
                                           "resume": f"1 cours ajouté ({x.titre})"})
    data["journal"] = data["journal"][-40:]
    SITE.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf8")
    print(f"Cours ajouté : {x.titre} ({cid}) dans {fil['nom']}")


if __name__ == "__main__":
    main()
