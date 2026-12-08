"""Compare le contenu de l'artefact en ligne avec celui du dépôt, avant de republier l'artefact.

    python outils/comparer_artefact.py chemin/vers/index_en_ligne.html

Sert à repérer une modification faite directement dans l'artefact (par exemple par le collègue)
pour la reporter dans src/donnees/site.json au lieu de l'écraser.
Sortie 0 si identique, 1 s'il y a des différences.
"""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import construire  # noqa: E402


def extraire(html):
    d = '<script type="application/json" id="site-data">'
    i = html.index(d) + len(d)
    return json.loads(html[i:html.index("</script>", i)])


def a_plat(data):
    out = {}
    for f in data["filieres"]:
        out[f"filière {f['id']}"] = {k: v for k, v in f.items() if k != "cours"}
        for c in f["cours"]:
            out[f"cours {c['id']}"] = {k: v for k, v in c.items() if k != "chapitres"}
            for ch in c["chapitres"]:
                out[f"chapitre {c['id']}/{ch['id']}"] = {k: v for k, v in ch.items() if k != "ressources"}
                for r in ch["ressources"]:
                    out[f"ressource {c['id']}/{ch['id']}/{r['id']}"] = r
    out["site"] = {k: v for k, v in data["site"].items() if k not in ("maj", "rev")}
    out["annonces"] = data.get("annonces", [])
    return out


def main():
    en_ligne = extraire(Path(sys.argv[1]).read_text(encoding="utf8"))
    gabarit = (construire.SRC / "portail.html").read_text(encoding="utf8")
    depot = construire.version_artefact(gabarit, json.loads((construire.SRC / "donnees" / "site.json").read_text(encoding="utf8")))
    a, b = a_plat(en_ligne), a_plat(depot)
    diff = False
    for k in sorted(set(a) | set(b)):
        if k not in b: print("SEULEMENT DANS L'ARTEFACT :", k, json.dumps(a[k], ensure_ascii=False)[:200]); diff = True
        elif k not in a: print("SEULEMENT DANS LE DÉPÔT   :", k); diff = True
        elif a[k] != b[k]:
            diff = True
            print("MODIFIÉ :", k)
            for c in sorted(set(a[k]) | set(b[k])):
                if a[k].get(c) != b[k].get(c):
                    print(f"   {c} : artefact={json.dumps(a[k].get(c), ensure_ascii=False)[:120]} | dépôt={json.dumps(b[k].get(c), ensure_ascii=False)[:120]}")
    print("Différences trouvées." if diff else "Identique : l'artefact peut être republié sans rien perdre.")
    sys.exit(1 if diff else 0)


if __name__ == "__main__":
    main()
