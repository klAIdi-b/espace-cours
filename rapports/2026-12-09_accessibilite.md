# Audit d'accessibilité, 09.12.2026 (agent accessibilite-inclusion)

Site audité en ligne : https://klaidi-b.github.io/espace-cours/ (portail et 63 ressources de `docs/ressources/`).
Norme visée : WCAG 2.2 niveau AA. Rien n'a été modifié dans le dépôt.

## Méthode

Aucun outil d'audit n'est installé dans le projet (axe-core prévu par la fiche, absent). L'audit a donc été fait par scripts exécutés dans le navigateur intégré, sur le site publié :

- portail : 38 vues (accueil, pages de filière, de cours, de classe, mini-jeux, Au bureau, recherche), en clair et en sombre, à 1366 × 768 et 320 × 640 ;
- 63 ressources chargées une à une (même origine) : écran d'ouverture en clair et en sombre à 1366 × 768, puis à 320 × 640 ;
- états intérieurs (question affichée, réponse validée, correction) joués à la main sur au moins une page de chaque famille : révisions à thèmes (6 pages), révisions compactes (3), ateliers (1), Au bureau (1), mini-jeux (1), et chacune des pages uniques (offre et demande, biens et rareté, Fiscalab, quiz CG1 à CG3, révisions espacées, données et sécurité) ;
- parcours au clavier réel (touche Tab, Entrée, Ctrl K, flèches, Échap) sur T1 (accueil vers une classe), T4 (page de cours) et T8 (recherche « elasticiter »).

Mesures faites par script : contrastes calculés sur les couleurs appliquées (texte et contours de champs), noms accessibles, doublons de noms, images sans alternative, titres, langue, champs sans étiquette, cibles inférieures à 24 px, focus visible, régions `aria-live`, règles `prefers-reduced-motion`, défilement horizontal à 320 px, espacement du texte (critère 1.4.12), longueur de ligne, italique, majuscules et justification.

Le zoom à 200 % a été vérifié par l'équivalent le plus exigeant, la largeur de 320 px (critère 1.4.10). Le préfixe « observé » signale une mesure faite sur la page en ligne, « code » une lecture du fichier source.

## Verdict global

Le portail est de très bon niveau : aucun écart de contraste en clair ni en sombre, focus bien visible, lien d'évitement, recherche exemplaire (combobox, nombre de résultats annoncé, Échap qui ferme et rend le focus), états annoncés sur les chapitres et les coches. La couche commune a réglé la langue (63 pages en `fr`) et les contrastes de texte (aucun écart mesuré sur les 63 pages, en clair comme en sombre).

Les écarts restants sont dans les ressources, surtout dans ce qui se passe après une réponse : trois pages ne se font pas au clavier, et dans une trentaine de pages la correction n'est pas annoncée ou le focus se perd.

## Les cinq constats les plus importants

1. **Bloquant.** Le cycle conjoncturel se touche à la souris seulement (3 pages). Critère 2.1.1 Clavier.
2. **Gênant.** Correction juste ou fausse non annoncée aux lecteurs d'écran (environ 18 pages). Critère 4.1.3 Messages d'état.
3. **Gênant.** Après « Valider » ou « Comparer », le focus retombe en haut de la page (environ 39 pages). Critère 2.4.3 Parcours du focus.
4. **Gênant.** Contours des zones de saisie et des listes déroulantes trop pâles, 1,4:1 à 1,6:1 (environ 40 pages). Critère 1.4.11 Contraste du contenu non textuel.
5. **Gênant.** Quiz CG1 à CG3, 30 secondes par question même en mode « S'entraîner », sans moyen d'allonger. Critère 2.2.1 Réglage du délai.

## Constats détaillés

### Bloquant

**B1. Zones du cycle conjoncturel inaccessibles au clavier** (2.1.1 Clavier, 4.1.2 Nom, rôle et valeur)
- Pages (3) : `revisions-conjoncture`, `revisions-politiques-economiques`, `revision-generale-b4-economie`.
- Preuve (observé et code) : la consigne « 1. Touchez la zone du cycle » repose sur des `<rect data-z>` d'un SVG avec `onclick` (fonction `bindZ`, ligne 348 à 349 des fichiers source). Aucun n'est focalisable, aucun n'a de nom. Sans zone choisie, « Valider » répond « Répondez aux trois étapes. » La question ne peut pas être terminée au clavier ni avec un lecteur d'écran.
- Profils : Sara (clavier), tout élève avec lecteur d'écran ou contacteur.
- Correction : dans le fichier de ressource (moteur commun aux trois pages), afficher sous le graphique quatre vrais boutons « Expansion, Haute conjoncture, Récession, Dépression » (ou les noms utilisés) qui font la même chose que les zones. Le graphique reste pour la souris et le doigt. Effort S (même correction copiée dans les trois fichiers).

### Gênant

**G1. Correction non annoncée** (4.1.3 Messages d'état)
- Révisions compactes (13 pages, même moteur) : l'encadré `.fb` (« Le client est convaincu. +2 pt », « Analyse complète juste. ») est inséré hors de toute région `aria-live`. Observé sur `revisions-agence-marketing` et `revisions-conjoncture`, même code sur les 11 autres.
- Ateliers (3 pages, `atelier-evenements-d1`, `atelier-flux-cg5`, `atelier-marketing-cg4`) : dans la partie Quiz, l'encadré « Juste » n'est dans aucune région annoncée. Observé sur `atelier-flux-cg5`.
- `offre-demande-et-prix` : les réponses deviennent seulement vertes ou rouges, l'explication apparaît sans annonce (observé).
- `histoire-economique` : message « Bravo, tout est dans le bon ordre » ou « N sur M bien placés » sans région annoncée (code, aucune région `aria-live` dans la page).
- Correctes : révisions à thèmes et fonctions Excel (région `aria-live` déjà présente, observé sur 6 pages), mini-jeux, données et sécurité (`#annonce`), Fiscalab (`role="status"`), révisions espacées, Au bureau et biens et rareté (tout le `<main>` est annoncé, voir M6).
- Profils : élèves avec lecteur d'écran.
- Correction : par la couche commune pour les familles « révisions compactes » et « ateliers » (une région `role="status"` permanente ajoutée par `couche_ressources.py`, qui reçoit le texte de chaque nouvel encadré `.fb` ou `.feedback`), sans toucher la logique des pages. Pour `offre-demande-et-prix` et `histoire-economique`, dans le fichier de ressource. Effort S à M.

**G2. Focus perdu après une réponse** (2.4.3 Parcours du focus)
- Révisions compactes (13), Au bureau (24, après « Comparer avec un professionnel »), `offre-demande-et-prix`, `biens-rarete-et-prix` : le bouton cliqué disparaît au nouveau rendu et le focus retombe sur `<body>` (observé). L'élève au clavier doit repartir du haut de la page à chaque question.
- Correctes : révisions à thèmes, ateliers, mini-jeux, données et sécurité, révisions espacées, quiz CG1 (le focus va sur « Question suivante » ou « Continuer »).
- Correction : dans la couche commune pour les familles « révisions compactes » et « Au bureau » (après un nouveau rendu, si le focus est sur `<body>`, le placer sur le premier bouton de suite ou sur l'encadré de correction rendu focalisable). Dans le fichier de ressource pour les deux pages uniques. Effort S.

**G3. Contours de champs trop pâles** (1.4.11 Contraste du contenu non textuel)
- Au bureau (24 pages) : zone « Votre réponse » (`textarea`), bordure `#D9D3C7` sur blanc, 1,49:1 en clair, 1,50:1 en sombre (`#3A3944` sur `#1C1B22`). Observé.
- Révisions à thèmes (listes déroulantes « Mot manquant », observé sur `revision-assurances` et `revisions-evaluation-2`) : bordure `#D9D3C7` sur blanc, 1,4:1.
- `quiz-cg1-a-cg3` : champ « Prénom », 1,57:1.
- Cause : la couche donne aux variables `--ligne` et `--line` le rôle « trait » (`#D9D3C7` / `#3A3944`), pensé pour les filets, alors que DESIGN.md prévoit `--trait-champ` (`#8A8794` en clair, `#6E6C78` en sombre) pour les champs.
- Correction : par la couche commune, une règle `input, select, textarea { border-color: var(--ec-trait-champ) }` avec les deux valeurs de la charte (3,6:1 et 3,3:1 environ). Aucun changement de couleur de la charte. Effort S.

**G4. Choix sélectionné non annoncé** (4.1.2 Nom, rôle et valeur)
- Révisions compactes (13 pages) : les boutons de réponse (`.chip`, `.opt`) indiquent le choix par la classe `sel` et un contour citron ou encre, sans `aria-pressed`. Le lecteur d'écran ne dit pas quelle réponse est choisie avant « Valider ». Les révisions à thèmes, elles, ont `aria-pressed` (observé).
- Correction : dans le moteur des révisions compactes (fichier de ressource, 13 copies) ou, en attendant, par la couche (ajout de `aria-pressed` selon la classe `sel`, ce qui serait une rustine). Effort S à M.

**G5. Temps limité dans le quiz CG1 à CG3** (2.2.1 Réglage du délai)
- `quiz-cg1-a-cg3` : 30 secondes par question avec une barre qui se vide, y compris en mode « S'entraîner sans code, sans classement ». Rien pour arrêter ou allonger le temps. Les points dépendent de la rapidité.
- Profils : Aylin (lit lentement, français langue seconde), élèves dyslexiques.
- Correction : dans le fichier de ressource, en mode entraînement seulement, retirer le chronomètre ou proposer « sans limite de temps ». Le mode projection en classe peut garder le temps, c'est la règle du jeu. Effort S.
- Pour comparaison, `revision-generale-b4-economie` propose « Défi de 3 minutes » à côté de « 10 questions, sans chrono » : c'est conforme.

**G6. Contraste du bouton « Question suivante » du quiz CG1 à CG3** (1.4.3 Contraste minimum)
- Blanc sur orange `#E8601C`, 3,43:1 pour un texte de 18 px non gras (il faut 4,5:1). Observé, une page. La page est laissée hors couche de couleurs par choix (DESIGN.md).
- Correction : texte `#16151C` sur le même orange (environ 5,5:1), par la couche commune (comme pour le bouton de suivi) ou dans le fichier. Effort S.

**G7. Juste ou faux montré par la couleur seule** (1.4.1 Utilisation de la couleur)
- `offre-demande-et-prix` : après un clic, la réponse choisie et la bonne réponse changent seulement de fond et de bordure (vert ou rouge), sans icône ni mot. Le texte d'explication qui suit ne dit pas « juste » ou « faux » en tête. Observé.
- Correction : dans le fichier de ressource, ajouter devant l'explication « Juste. » ou « Pas tout à fait. » (comme `biens-rarete-et-prix` le fait déjà), et un signe sur la réponse. Effort S.

### Mineur

**M1. Boutons de même nom dans une liste** (2.4.6 En-têtes et étiquettes)
- Révisions compactes (13) : « Commencer » ×4 et « Rappel et série » ×3 à 6 sans le nom du thème. Ateliers (3) : « Commencer » ×5, « Jouer » ×5, « Réviser » ×6. `fonctions-excel-e3` et `remediation-evaluation-2` : « Commencer » répété (la couche nomme déjà ces boutons dans les autres révisions à thèmes). Mini-jeux (3) : « Jouer » ×6. Fiscalab : « Choisir ce dossier » ×4. Portail, Au bureau : « Faire l'exercice » et « Exemple guidé » ×12 (le contexte de la carte suffit au sens de 2.4.4).
- Correction : par la couche commune, la même méthode que pour « Commencer : thème » des révisions à thèmes, étendue aux familles compactes, ateliers et mini-jeux. Effort S.

**M2. Structure des titres** (1.3.1 Information et relations, bonne pratique)
- Portail : saut de h1 à h3 sur les pages de filière et les listes Mini-jeux et Au bureau (12 vues).
- Révisions à thèmes (15) : pendant une série, la question est un h3 sous le h1. `biens-rarete-et-prix`, `revision-donnees-et-securite` : même saut.
- Au bureau (24) et diaporamas (`biens-rarete-et-prix`) : après le premier écran, il n'y a plus de h1, la page commence au h2.
- Correction : portail (`src/portail.html`, titres de section en h2) et, pour les ressources, couche commune possible mais mieux dans les fichiers. Effort S.

**M3. Petites cibles** (2.5.8 Taille de la cible, minimum)
- `offre-demande-et-prix` : 11 points de navigation de 10 × 10 px espacés de 16 px. Toléré parce que « Précédent » et « Suivant » font la même chose, mais gênant au doigt. Le point actif n'a pas `aria-current`.
- Mini-jeux (3) : « Effacer mes étoiles » 20 px de haut ; portail Au bureau : « Page de la filière » 21 px. Tolérés par l'espacement.
- Coches « fait » du portail : 36 × 36 px, conformes au seuil de 24 px mais sous les 44 px visés par la charte.
- Correction : dans le fichier pour les points (zone cliquable de 24 px autour du point visible) ; portail pour les coches si la charte de 44 px doit s'appliquer. Effort S.

**M4. Étoiles des mini-jeux** (4.1.2)
- `aria-label="0 étoiles sur 3"` posé sur un `<span>` sans rôle : beaucoup de lecteurs d'écran l'ignorent et lisent « étoile étoile étoile ». 3 pages.
- Correction : couche commune ou fichier, `role="img"` sur ce span. Effort S.

**M5. Titre de l'onglet identique sur toutes les vues du portail** (2.4.2 Titre de page)
- « Espace cours commerce » quelle que soit la vue (cours, filière, classe). Correction dans le portail : « Économie (B4) · Espace cours ». Effort S.

**M6. Régions annoncées trop larges** (4.1.3, à vérifier au lecteur d'écran)
- Au bureau (24), `biens-rarete-et-prix`, `revisions-espacees` : tout le `<main>` est en `aria-live="polite"`. Chaque changement d'écran risque d'être relu en entier. Fiscalab insère son `role="status"` en même temps que le message, qui peut ne pas être annoncé.
- Correction : dans les fichiers ou par la couche, une région annoncée limitée au message de correction. Effort S à M.

**M7. Mouvement**
- Le portail et 61 pages coupent leurs animations avec `prefers-reduced-motion`, ou n'en ont pas. `revision-donnees-et-securite` garde de courtes transitions (0,15 à 0,3 s) sans règle de réduction. Pas exigé au niveau AA (2.3.3 est AAA). Correction facultative par la couche.

**M8. Ouverture dans un nouvel onglet sans le dire**
- Portail : les liens vers les ressources ont `target="_blank"`, alors que CLAUDE.md dit que les ressources s'ouvrent dans le même onglet. Pas un écart AA, mais déroutant pour un lecteur d'écran (le bouton Retour ne marche plus). Correction dans le portail : même onglet, ou mention « nouvel onglet » dans le nom. À trancher par Le K.

## Lisibilité pour les élèves dyslexiques et en français langue seconde

Observé
- Police Atkinson Hyperlegible Next sur les 63 pages et le portail, corps 17 px dans le portail, interligne 1,5 partout, aucun texte justifié, majuscules seulement sur des étiquettes courtes (une ligne d'en-tête « ECCG … DCO A » dans les révisions à thèmes).
- Lignes trop longues sur ordinateur (au-delà d'environ 80 caractères) : révisions compactes (jusqu'à 120 caractères, textes d'introduction en 14 px), `revision-assurances` et révisions à thèmes (120), `fiscalab` (160), `revision-donnees-et-securite` (160, en 13 px et en italique), Au bureau (95).
- Juste et faux sont nommés en toutes lettres (« Bonne réponse », « À revoir », « Pas tout à fait ») partout sauf `offre-demande-et-prix` (G7).
- Le portail et les ressources gardent le vouvoiement, sauf Fiscalab et le ticket de sortie (« Ton prénom ») qui tutoient. Contenu de Le K, signalé seulement.

Proposition (confort, par la couche commune) : `max-width: 70ch` sur les paragraphes des ressources, texte d'au moins 16 px, pas d'italique sur les paragraphes longs. Effort S.

## Ce qui est conforme (observé)

- Langue déclarée : portail `fr-CH`, 63 ressources `fr`.
- Contraste du texte : aucun écart sur les 38 vues du portail et les écrans d'ouverture des 63 ressources, en clair et en sombre, ni dans les états de correction joués (sauf G6).
- Aucune image sans alternative, aucun bouton ni lien sans nom, aucun champ sans étiquette.
- 320 px : aucun défilement horizontal sur le portail (38 vues) ni sur les 63 ressources (écran d'ouverture et 9 états intérieurs). Seule la bande des filières défile de côté, ce qui est voulu.
- Espacement du texte (1.4.12) : rien n'est coupé sur le portail et 5 ressources testées.
- Clavier sur le portail : lien « Aller au contenu », focus visible (contour de 2,4 px encre ou citron), focus placé sur le contenu à chaque changement de vue, recherche Ctrl K en combobox avec `aria-activedescendant`, « 2 résultats » annoncé, Échap qui ferme et rend le focus. Chapitres en `aria-expanded`, coches en `aria-pressed` avec le titre de la ressource, `aria-current` dans le fil d'Ariane et les onglets.
- Glisser-déposer : `histoire-economique` (boutons Monter et Descendre) et `revision-donnees-et-securite` (catégories en boutons) ont une solution sans glisser (2.5.7).

## Ce qui n'a pas pu être vérifié sans lecteur d'écran réel

- Ce qui est réellement lu, dans quel ordre et à quel moment : annonces des régions `aria-live` (surtout quand tout le `<main>` est annoncé, M6, et le `role="status"` de Fiscalab), lecture des graphiques SVG (offre et demande, cycle), des pistes de progression ajoutées par la couche.
- Les gestes de TalkBack (Android) et VoiceOver (iPhone) sur téléphone, le mode contraste élevé de Windows (couleurs forcées), le vrai zoom du navigateur à 200 % (remplacé par la largeur 320 px, plus exigeante).
- Les états intérieurs de toutes les pages : une page par famille a été jouée, les autres pages de la même famille sont supposées identiques parce qu'elles partagent le même moteur.
- `prefers-reduced-motion` : règles CSS relevées, effet non simulé dans le navigateur intégré.
- Le temps restant à la fin du chrono du quiz CG1 (ce qui se passe à zéro) n'a pas été attendu.

## Remarque sur le test

Le navigateur intégré garde des données d'essai sur l'origine klaidi-b.github.io (progression de quelques révisions, Au bureau, Fiscalab, thème). Elles ne concernent que ce navigateur, pas les élèves.

## Récapitulatif des corrections par endroit

| Où | Constats | Pages touchées |
|---|---|---|
| Couche commune (`outils/couche_ressources.py`) | G3 contours des champs, G1 et G2 pour les familles compactes, ateliers et Au bureau, G6, M1, M4, lisibilité | environ 55 |
| Fichiers de ressource | B1 cycle (3), G4 moteur compact (13), G5 et G6 quiz CG1, G7 et M3 offre et demande, G1 histoire | 3 à 13 selon le constat |
| Portail (`src/portail.html`) | M2 titres, M5 titre d'onglet, M8 nouvel onglet, coches de 44 px | 1 gabarit |
