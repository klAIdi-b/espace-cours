"""Publier le site en un geste (09.12.2026, étape 14).

    python outils/publier.py           vérifie, construit, montre ce qui part, demande, puis envoie sur GitHub
    python outils/publier.py --essai   fait tout sauf récupérer, enregistrer (commit) et envoyer (push)

Ordre : dossier docs/ libre, récupération des changements distants (git pull --ff-only), construction et
filet de sécurité, liste des changements, deux questions, commit et push, attente de GitHub Pages si `gh`
est connecté, rappel pour l'artefact claude.ai. Python standard seulement.
Ne modifie jamais la configuration de Git : l'identité et le dossier sûr passent par « git -c ».

Codes de sortie : 0 publié, rien à publier, refusé ou essai terminé ; 1 arrêté (problème expliqué à l'écran).
"""
import argparse, datetime, json, os, re, shutil, subprocess, sys, time
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
DOCS = RACINE / "docs"
# Identité des commits existants, utilisée seulement si Git n'en a aucune
NOM, COURRIEL = "Le K", "klAIdi-b@users.noreply.github.com"
LOCAL = re.compile(r"^ressources/([a-z0-9-]+)\.html")


class Arret(Exception):
    """Arrêt propre : message à afficher, rien n'est cassé."""


def dire(texte=""):
    print(texte, flush=True)


# ---------- Git, sans jamais toucher la configuration ----------

def _identite_manquante():
    for cle in ("user.name", "user.email"):
        r = subprocess.run(["git", "-c", f"safe.directory={RACINE.as_posix()}", "config", "--get", cle],
                           cwd=RACINE, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0 or not r.stdout.strip():
            return True
    return False


IDENTITE = None


def git(*args, verifier=True):
    global IDENTITE
    if IDENTITE is None:
        IDENTITE = ["-c", f"user.name={NOM}", "-c", f"user.email={COURRIEL}"] if _identite_manquante() else []
    cmd = ["git", "-c", f"safe.directory={RACINE.as_posix()}", "-c", "core.quotepath=false", *IDENTITE, *args]
    r = subprocess.run(cmd, cwd=RACINE, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
    if verifier and r.returncode != 0:
        raise Arret("Git a refusé la commande « git " + " ".join(args) + " ».\n" + (r.stderr or r.stdout).strip())
    return r


# ---------- 1. docs/ ne doit pas être tenu ouvert ----------

def docs_libre():
    """Un serveur lancé depuis docs/ (cd docs) ou un fichier ouvert empêche de reconstruire docs/.
    Essai : renommer docs/ puis le remettre aussitôt. Sous Windows, le renommage échoue dans ce cas, sans rien changer."""
    if not DOCS.exists():
        return
    essai = DOCS.with_name("docs.verif-publier")
    if essai.exists():
        raise Arret(f"Le dossier {essai.name} traîne d'un essai précédent. Supprimez-le, puis relancez.")
    try:
        os.rename(DOCS, essai)
    except OSError:
        raise Arret("Le dossier docs/ est ouvert par un autre programme, sans doute le serveur local.\n"
                    "Fermez la fenêtre où tourne le serveur local, puis relancez.")
    for _ in range(20):
        try:
            os.rename(essai, DOCS)
            return
        except OSError:
            time.sleep(0.25)
    raise Arret(f"Le dossier docs/ a été renommé en {essai.name} et n'a pas pu reprendre son nom.\n"
                f"Renommez-le en docs, puis relancez.")


# ---------- 2. Récupérer les changements distants ----------

def recuperer():
    if git("status", "--porcelain", "--untracked-files=no", verifier=False).stdout.strip():
        dire("  Des fichiers sont modifiés sur cet ordinateur. La récupération les laisse tels quels.")
    r = git("pull", "--ff-only", verifier=False)
    if r.returncode == 0:
        dire("  " + ("Déjà à jour." if "Already up to date" in r.stdout or "Déjà à jour" in r.stdout
                     else "Changements récupérés."))
        return
    err = (r.stderr + r.stdout).lower()
    if "could not resolve host" in err or "unable to access" in err or "failed to connect" in err:
        cause = "Pas de connexion à GitHub. Vérifiez Internet, puis relancez."
    elif "would be overwritten" in err or "seraient écrasés" in err:
        cause = ("Un collègue a modifié en ligne des fichiers que vous avez aussi modifiés ici.\n"
                 "Rien n'a été changé. Demandez à Claude de réunir les deux versions.")
    elif "not possible to fast-forward" in err or "diverg" in err or "fast-forward" in err:
        cause = ("La version en ligne et la vôtre ont chacune des changements que l'autre n'a pas.\n"
                 "Rien n'a été changé. Demandez à Claude de réunir les deux versions.")
    elif "authentication" in err or "could not read username" in err or "403" in err:
        cause = "GitHub demande de vous identifier. Rien n'a été changé. Demandez à Claude de vérifier la connexion à GitHub."
    else:
        cause = "La récupération a échoué. Rien n'a été changé.\nDétail : " + (r.stderr or r.stdout).strip()
    raise Arret(cause)


# ---------- 3. Construire et passer le filet ----------

def construire():
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    r = subprocess.run([sys.executable, str(RACINE / "outils" / "construire.py")], cwd=RACINE,
                       capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    sortie = r.stdout + r.stderr
    k = sortie.find("CONTRÔLES AVANT PUBLICATION")
    if k >= 0:
        debut = sortie.rfind(chr(10), 0, max(sortie.rfind(chr(10), 0, k), 0)) + 1  # la ligne de « ===== » au-dessus du titre
        bilan = sortie[debut:]
    else:
        bilan = sortie[-3000:]
    dire(bilan.rstrip())
    if r.returncode != 0:
        if k < 0:
            raise Arret("La construction a échoué avant le filet de sécurité. Rien n'est parti.\n"
                        "Montrez ce message à Claude.")
        raise Arret("Le filet de sécurité bloque la publication. Rien n'est parti.\n"
                    "Corrigez les points ci-dessus (ou demandez à Claude), puis relancez.")


# ---------- 4. Ce qui va partir ----------

def titres_ressources():
    try:
        data = json.loads((RACINE / "src" / "donnees" / "site.json").read_text(encoding="utf-8"))
    except Exception:
        return {}
    t = {}
    for f in data.get("filieres", []):
        for c in f.get("cours", []):
            for ch in c.get("chapitres", []):
                for r in ch.get("ressources", []):
                    for cle in ("url", "exemple"):
                        m = LOCAL.match(r.get(cle) or "")
                        if m and m.group(1) not in t:
                            t[m.group(1)] = r.get("titre", "")
    return t


def changements():
    """(changés ici, tout ce qui partira) : listes de (état, chemin). « Tout » ajoute ce qui est déjà
    enregistré sur cet ordinateur mais pas encore envoyé (publication précédente interrompue)."""
    ici = []
    for l in git("status", "--porcelain", "--untracked-files=all").stdout.splitlines():
        etat, chemin = l[:2], l[3:]
        if " -> " in chemin:
            chemin = chemin.split(" -> ", 1)[1]
        ici.append((etat, chemin.strip('"')))
    tout = list(ici)
    vus = {p for _, p in ici}
    r = git("diff", "--name-status", "@{u}", "HEAD", verifier=False)
    if r.returncode == 0:
        for l in r.stdout.splitlines():
            morceaux = l.split("\t")
            if len(morceaux) >= 2 and morceaux[-1] not in vus:
                tout.append((morceaux[0][0] + " ", morceaux[-1]))
                vus.add(morceaux[-1])
    return ici, tout


def resume(tout):
    """Texte à afficher, phrase par défaut, artefact changé ou non."""
    titres = titres_ressources()
    groupes = {"ajout": [], "modif": [], "retrait": [], "contenu": [], "portail": [], "artefact_src": [],
               "outils": [], "autres": []}
    genere = 0
    artefact = False
    for etat, p in tout:
        if p.startswith("docs/"):
            genere += 1
            continue
        if p.startswith("artefact/"):
            artefact = True
            continue
        if p.startswith("src/ressources/") and p.endswith(".html"):
            nom = p[len("src/ressources/"):-5]
            lib = f"{titres.get(nom) or nom} ({nom}.html)"
            g = "ajout" if "?" in etat or "A" in etat else "retrait" if "D" in etat else "modif"
            groupes[g].append(lib)
        elif p == "src/donnees/site.json":
            groupes["contenu"].append("contenu du site (cours, chapitres, textes)")
        elif p == "src/portail.html":
            groupes["portail"].append("page d'accueil du site GitHub")
        elif p == "src/portail_artefact.html":
            groupes["artefact_src"].append("page d'accueil de l'artefact claude.ai")
        elif p.startswith("outils/"):
            groupes["outils"].append(p + (" (nouveau)" if "?" in etat or "A" in etat else " (supprimé)" if "D" in etat else ""))
        else:
            groupes["autres"].append(p + (" (nouveau)" if "?" in etat else " (supprimé)" if "D" in etat else ""))
    noms = [("ajout", "Ressources ajoutées"), ("modif", "Ressources modifiées"), ("retrait", "Ressources retirées"),
            ("contenu", "Contenu"), ("portail", "Site"), ("artefact_src", "Artefact"), ("outils", "Outils"),
            ("autres", "Autres fichiers")]
    texte = []
    for cle, titre in noms:
        if groupes[cle]:
            texte.append(f"  {titre} :")
            texte += [f"    - {x}" for x in groupes[cle][:15]]
            if len(groupes[cle]) > 15:
                texte.append(f"    - et {len(groupes[cle]) - 15} autres")
    if artefact:
        texte.append("  Artefact claude.ai reconstruit (artefact/index.html), à republier ensuite depuis Claude")
    if genere:
        texte.append(f"  Pages publiées reconstruites (docs/) : {genere} fichier{'s' if genere > 1 else ''}")
    # Phrase par défaut
    parts = []
    if groupes["ajout"]:
        parts.append("ajout de " + (groupes["ajout"][0].split(" (")[0] if len(groupes["ajout"]) == 1
                                     else f"{len(groupes['ajout'])} ressources"))
    if groupes["modif"]:
        parts.append(groupes["modif"][0].split(" (")[0] if len(groupes["modif"]) == 1
                     else f"{len(groupes['modif'])} ressources modifiées")
    if groupes["retrait"]:
        parts.append(f"{len(groupes['retrait'])} ressource{'s' if len(groupes['retrait']) > 1 else ''} retirée{'s' if len(groupes['retrait']) > 1 else ''}")
    if groupes["contenu"]:
        parts.append("contenu du site")
    if groupes["portail"] or groupes["artefact_src"]:
        parts.append("page d'accueil")
    if groupes["outils"]:
        parts.append("outils")
    phrase = ("Mise à jour : " + ", ".join(parts)) if parts else "Mise à jour du site du " + datetime.date.today().strftime("%d.%m.%Y")
    return texte, phrase, artefact


def en_avance():
    r = git("rev-list", "--count", "@{u}..HEAD", verifier=False)
    return int(r.stdout.strip()) if r.returncode == 0 and r.stdout.strip().isdigit() else 0


# ---------- 5. Questions ----------

def demander(question, defaut=""):
    try:
        rep = input(question)
    except EOFError:
        dire()
        return defaut
    return rep.strip() or defaut


def oui(rep):
    return rep.strip().lower() in ("oui", "o", "yes", "y")


# ---------- 6. GitHub Pages ----------

def depot_github():
    url = git("remote", "get-url", "origin", verifier=False).stdout.strip()
    m = re.search(r"github\.com[:/]([^/]+)/([^/]+?)(\.git)?$", url)
    return f"{m.group(1)}/{m.group(2)}" if m else None


def attendre_pages(sha):
    gh = shutil.which("gh")
    depot = depot_github()
    if not gh or not depot:
        dire("Le site sera en ligne dans une à deux minutes.")
        return
    if subprocess.run([gh, "auth", "status"], capture_output=True).returncode != 0:
        dire("Le site sera en ligne dans une à deux minutes.")
        return
    dire("Attente de la mise en ligne par GitHub Pages (quelques minutes au plus)…")
    fin = time.time() + 600
    vu = False
    while time.time() < fin:
        r = subprocess.run([gh, "run", "list", "-R", depot, "--commit", sha, "--limit", "5",
                            "--json", "status,conclusion,workflowName"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        try:
            runs = [x for x in json.loads(r.stdout or "[]") if "pages" in x.get("workflowName", "").lower()]
        except ValueError:
            runs = []
        if runs:
            vu = True
            x = runs[0]
            if x.get("status") == "completed":
                if x.get("conclusion") == "success":
                    dire("En ligne. Pensez à actualiser la page dans le navigateur.")
                else:
                    dire("GitHub Pages signale un échec de mise en ligne. Vos fichiers sont bien envoyés ;\n"
                         "demandez à Claude de regarder.")
                return
        time.sleep(10)
    dire("La mise en ligne prend plus longtemps que d'habitude. Vos fichiers sont envoyés ;\n"
         "le site devrait suivre." if vu else "Le site sera en ligne dans une à deux minutes.")


def rappel_artefact():
    dire()
    dire("À faire ensuite : l'artefact claude.ai a changé lui aussi.")
    dire("Il ne peut pas être mis à jour depuis cet ordinateur. Dans Claude, demandez")
    dire("« Mets à jour l'artefact ».")


# ---------- Déroulé ----------

def principal(essai):
    dire("Publier le site Espace cours" + (" (mode essai : rien ne sera envoyé)" if essai else ""))
    dire()
    dire("1. Dossier docs/ libre")
    docs_libre()
    dire("  OK.")
    dire()
    dire("2. Changements en ligne")
    if essai:
        dire("  Mode essai : récupération sautée.")
    else:
        recuperer()
    dire()
    dire("3. Construction et contrôles")
    construire()
    dire()
    ici, tout = changements()
    avance = 0 if essai else en_avance()
    if not tout and not avance:
        dire("Rien à publier : le site en ligne est déjà à jour.")
        return 0
    texte, phrase, artefact = resume(tout)
    dire("4. Ce qui va partir")
    if texte:
        dire("\n".join(texte))
    if avance:
        dire(f"  Déjà enregistré sur cet ordinateur, pas encore envoyé : {avance} publication{'s' if avance > 1 else ''}.")
    dire()
    if not oui(demander("Publier sur GitHub ? (oui/non) ")):
        dire("Rien n'est parti. Vos changements restent sur cet ordinateur.")
        return 0
    if ici:
        phrase = demander(f"En une phrase, ce qui change [{phrase}] : ", phrase)
    if essai:
        dire()
        dire("Mode essai terminé : rien n'a été enregistré ni envoyé.")
        dire(f"  Phrase retenue : {phrase}")
        if artefact:
            rappel_artefact()
        return 0
    dire()
    dire("5. Envoi")
    if ici:
        git("add", "-A")
        git("commit", "-q", "-m", phrase)
    r = git("push", verifier=False)
    if r.returncode != 0:
        raise Arret("L'envoi vers GitHub a échoué. Vos changements sont enregistrés sur cet ordinateur ;\n"
                    "relancez plus tard, ils partiront avec la prochaine publication.\nDétail : " + r.stderr.strip())
    sha = git("rev-parse", "HEAD").stdout.strip()
    dire(f"  Envoyé ({sha[:7]}).")
    attendre_pages(sha)
    if artefact:
        rappel_artefact()
    return 0


def main():
    for flux in (sys.stdout, sys.stderr):
        try:
            flux.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Publier le site Espace cours sur GitHub.")
    ap.add_argument("--essai", action="store_true", help="tout faire sauf récupérer, enregistrer et envoyer")
    a = ap.parse_args()
    if not shutil.which("git"):
        dire("Git n'est pas installé sur cet ordinateur. Demandez à Claude de vous aider à l'installer.")
        return 1
    try:
        return principal(a.essai)
    except Arret as e:
        dire()
        dire("ARRÊT : " + str(e))
        return 1
    except KeyboardInterrupt:
        dire()
        dire("Interrompu. Rien n'est parti.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
