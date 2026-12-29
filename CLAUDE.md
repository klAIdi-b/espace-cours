# Espace cours, consignes pour Claude

**Nom public depuis le 29.12.2026 : « T'as compris ? », sous-titre « ton espace de révision »** (« Compris ? » sous l'icône de l'application). L'accueil avant le choix de la classe tutoie (titre, phrase, « Ta classe ») ; tout le reste du site garde le vouvoiement. « Espace cours » reste le nom technique (dépôt, adresse, clés `espace-cours-…`, codes « EC1. »), à ne jamais renommer.

Site de cours de Le K (enseignant en école de commerce à Genève, branches commerciales). Il n'est pas informaticien. Il veut que créer et publier reste simple. Faire le travail technique à sa place, lui demander seulement les décisions et les validations.

Répondre en français, vouvoiement sur le site, jamais de tiret cadratin, deux-points seulement quand ils sont indispensables, ton sobre.

Principes, à lire avant de concevoir une fonction : `PRODUCT.md` (pour qui, comment trancher, objectif suivi), `DESIGN.md` (charte), `SECURITY.md` (ce qu'on protège, risques acceptés).

## Ce que contient le dépôt

```
src/portail.html            gabarit du site GitHub (code et style), libre d'évoluer, contenu remplacé par __SITE_DATA__
src/portail_artefact.html   gabarit de l'artefact claude.ai, figé, ne pas modifier sans demande
src/donnees/site.json       tout le contenu, SOURCE UNIQUE (filières, cours, chapitres, ressources)
src/partage/apercu.png      image montrée quand un lien du site est partagé (1200 x 630)
src/ressources/*.html       une page par ressource (entraînement, quiz, révision, mini-jeux...)
src/maitrise/               mode maîtrise, un moteur (moteur.html) et un fichier de questions par chapitre (chapitres/*.json), format dans FORMAT.md
outils/construire.py        construit docs/ et artefact/index.html
outils/ajouter_ressource.py ajoute une page et son entrée dans le contenu
outils/ajouter_cours.py     ajoute un cours, et si besoin une filière
outils/maitrise.py          vérifie les chapitres du mode maîtrise et génère src/ressources/maitrise-*.html (lancé par construire.py)
outils/qualite_questions.py signale les questions à choix mal construites (lancé par construire.py, sans bloquer)
outils/comparer_artefact.py compare l'artefact en ligne et le dépôt avant de le republier
outils/config.json          adresse GitHub, artefact du portail, mode des liens de l'artefact
docs/                       GÉNÉRÉ, publié par GitHub Pages, ne jamais modifier à la main
artefact/index.html         GÉNÉRÉ, page à republier dans l'artefact « Espace cours commerce »
.claude/                    agents spécialisés et leur contexte commun
```

Deux versions sortent du même contenu
- **GitHub Pages** (https://klaidi-b.github.io/espace-cours/), version principale. Les ressources s'ouvrent dans le même onglet, avec une barre de retour « ← t'as COMPRIS ? » en haut.
- **Artefact claude.ai** (https://claude.ai/artifact/542eKy7LRPhmpUcr5BKpQd), gardé à jour. Avec `liens_dans_artefact` à `"claude"`, ses liens mènent aux artefacts d'origine. Avec `"github"`, ils mènent aux pages GitHub.

## Règles intouchables

1. Ne jamais modifier `docs/` ni `artefact/` à la main. Modifier `src/`, puis lancer `python outils/construire.py`.
2. Ce qui est caché aux élèves le reste (chapitres `visible: false`, cours `archive: true`, quiz Kahoot réservés à l'enseignant).
3. Ne jamais renommer une page de `src/ressources/` déjà publiée, ni changer un identifiant de cours. Des liens sont postés dans Google Classroom.
4. Ne jamais renommer une clé localStorage sans migration. Toutes les pages partagent la même origine sur GitHub, donc une nouvelle page utilise une clé propre, préfixée par son nom.
5. Aucune donnée d'élève ne quitte son appareil. Pas de traceur ni de mesure d'audience.
6. Aucun corrigé ni version enseignant dans le dépôt. Il est public.
7. Publier (push, artefact) seulement après l'accord de Le K.

## Procédures

### Ajouter une ressource
1. Créer la page HTML autonome (un seul fichier, styles et scripts dans la page). Si la compétence `artefacts-pedagogiques` est disponible, la suivre pour le contenu.
2. `python outils/ajouter_ressource.py --fichier <page.html> --cours <id> --chapitre <id> --titre "<titre>" --type <type>` (ou `--nouveau-chapitre "<titre>"`). Le script liste les cours et chapitres existants en cas d'erreur.
3. `python outils/construire.py`, puis vérifier en local (plus bas).
4. Après accord, publier sur GitHub, puis mettre à jour l'artefact.

Une ressource créée d'abord comme artefact claude.ai se récupère avec l'outil `read_file` des artefacts (`paths: ["index.html"]`), puis s'ajoute de la même façon avec `--artefact <lien claude.ai>`.

### Ajouter un mode maîtrise à un chapitre
Écrire `src/maitrise/chapitres/<nom>.json` selon `src/maitrise/FORMAT.md` (à partir des dossiers PROF de Le K, sans y déposer de corrigé), `python outils/maitrise.py --verifier`, puis `python outils/maitrise.py` et inscrire une seule fois la page `src/ressources/maitrise-<nom>.html` avec `ajouter_ressource.py` (`--type revision --duree "10 min par séance"`). Les pages `maitrise-*.html` sont générées : ne jamais les modifier à la main, modifier le JSON ou le moteur. Ne jamais renommer un fichier de chapitre publié (clé `maitrise-<nom>:v1`). La clé est reprise automatiquement par « Transférer ma progression ».

### Ajouter un cours ou une filière
`python outils/ajouter_cours.py --filiere <id> --titre "<titre>" --classe "<classe>" --description "<une phrase>"`. Pour une filière nouvelle, ajouter `--nouvelle-filiere "<nom>"` (et `--detail`). La couleur du cours vient de sa matière, `--matiere economie|marketing|finances|numerique|entreprise` (voir DESIGN.md) ; sans elle, couleur par défaut. Le cours est créé sans chapitre. Ajouter ensuite ses ressources avec `ajouter_ressource.py` et `--nouveau-chapitre`. Les titres, descriptions et objectifs sont ceux de Le K.

### Modifier une ressource ou le portail
Modifier `src/ressources/<nom>.html`, `src/donnees/site.json` ou `src/portail.html`, puis construire. Pour un texte de cours ou un réglage, `site.json` suffit.

### Vérifier en local
```bash
python outils/construire.py
cd docs && python -m http.server 8080
```
Ouvrir http://localhost:8080 au format téléphone et ordinateur. Le mode édition de l'ancien artefact n'existe pas sur GitHub, c'est normal.

`construire.py` signale aussi les questions à choix à relire (« X ou Y ? » suivi d'autres réponses, consigne avant la situation, bonne réponse nettement plus longue, réponse fourre-tout). Corriger avant de publier. Il lance ensuite le filet de sécurité (`outils/verifier.py`, relançable seul). Ne publier que si le bilan finit par « Tout est bon » ou « Rien ne bloque ». Les ajouts (page, cours, clé) s'inscrivent dans `outils/reference_publication.json`, à committer avec le reste.

Après chaque changement, `/verify` (`.claude/skills/verify/`) suit le parcours d'un élève sur téléphone et mesure le nombre de clics jusqu'aux révisions.

### Publier sur GitHub
Double-cliquer sur `Publier le site.bat` à la racine du dépôt (ou `python outils/publier.py`). L'outil vérifie que `docs/` n'est pas tenu ouvert par un serveur local, récupère les changements en ligne (`git pull --ff-only`), construit, passe le filet de sécurité, montre ce qui va partir, demande « Publier sur GitHub ? (oui/non) » et une phrase, puis enregistre et envoie. Il attend la mise en ligne si `gh` est connecté et rappelle de republier l'artefact quand `artefact/index.html` a changé. Il s'arrête sans rien envoyer si le filet bloque ou si la récupération échoue. `--essai` (aussi `Publier le site.bat --essai`) fait tout sauf récupérer, enregistrer et envoyer.

Solution de secours, à la main :
```bash
git add -A && git commit -m "<ce qui change>" && git push
```
GitHub Pages republie le dossier `docs/` en une à deux minutes.

### Mettre à jour l'artefact claude.ai
Nécessite les outils d'artefacts claude.ai (disponibles dans une conversation claude.ai, pas toujours dans Claude Code).
1. Récupérer la version en ligne, `read_file` avec le slug de `outils/config.json` et `paths: ["index.html"]`.
2. `python outils/comparer_artefact.py <fichier récupéré>`. S'il y a des différences, un collègue a modifié l'artefact directement. Les reporter dans `site.json` (après accord) avant d'aller plus loin.
3. Publier `artefact/index.html` dans l'artefact (`publish_files`, slug et version lue à l'étape 1, l'artefact est public).

## Agents

Neuf agents dans `.claude/agents/` (testeur élève, architecte de navigation, mobile d'abord, rédacteur d'interface, accessibilité, motivation, marketing digital, création web, contrôleur avant publication). Leur contexte commun est `.claude/contexte-espace-cours.md`. Lancer `controleur-publication` avant toute publication importante.
