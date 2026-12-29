# DESIGN.md, charte « Geist »

Validée par Le K le 10.12.2026 (maquette `rapports/maquettes/identite-geist/`). Ce fichier fait foi pour la charte graphique de la version GitHub d'Espace cours (portail et couche commune des ressources). Elle remplace la charte « Carnet vif », gardée pour mémoire dans `rapports/maquettes/carnet-vif-DESIGN.md`. L'artefact claude.ai (`src/portail_artefact.html`) n'est pas concerné et garde l'apparence « Carnet vif ».

## Idée

Un papier clair, de l'encre noire et quelques autocollants de couleur. Le violet électrique signale ce qui compte le plus sur l'écran, chaque matière a sa couleur de fond, et de petites étiquettes légèrement penchées servent de signature. Tout le reste est calme : beaucoup de blanc, une seule famille de caractères, des titres très grands.

Thème par défaut (décision de Le K, 10.12.2026) : clair pour tout le monde, quel que soit le réglage de l'appareil. Le sombre s'obtient seulement par le bouton de thème, et ce choix est gardé (`espace-cours-theme-v1`). Sur les ressources, la couche commune enregistre « clair » au premier passage. Deux pages gardent leur propre ambiance, sauf la barre commune : le quiz CG1 à CG3 (toujours sombre) et Fiscalab (toujours clair).

## Couleurs

Toutes les couleurs passent par des variables CSS déclarées dans `src/portail.html` (couche « Identité Geist »). Ne pas coder une couleur en dur ailleurs. La barre commune des ressources (`outils/construire.py`) reprend les mêmes valeurs.

| Rôle | Variable | Clair | Sombre |
|---|---|---|---|
| Fond général | `--fond` | #F5F2EC | #121016 |
| Cartes, lignes de liste | `--surface` | #FFFFFF | #1C1A22 |
| Fond secondaire (pied de page, pistes, jours vides) | `--surface-2` | #EAE5DC | #26232D |
| Texte et traits | `--encre` | #111014 | #F3F0EA |
| Texte secondaire | `--doux` | #5E5966 | #ADA8B8 |
| Texte secondaire appuyé | `--doux-fort` | #3F3A47 | #CBC6D4 |
| Filets | `--trait` | #DDD7CC | #34303C |
| Contour des champs (au moins 3:1) | `--trait-champ` | #8A8495 | #7E7A8A |
| Action (boutons, onglet actif) | `--action` / `--sur-action` | #111014 sur #FFFFFF | #F3F0EA sur #121016 |
| Couleur dominante | `--accent` / `--sur-accent` | #6B4EFF, texte #FFFFFF | #6B4EFF, texte #FFFFFF |
| Série, « Nouveau », « Prochaine étape » | `--jaune` | #FFD84D | #FFD84D |
| Fait, réussi | `--signal` + `--contour-signal` | #2FD39A cerclé #111014 | #2FD39A cerclé #F3F0EA |
| Texte « fait » | `--signal-texte` | #0F7A57 | #5FE3B2 |
| Focus clavier | `--focus` | #111014 | #F3F0EA |
| Noir et blanc fixes (posés sur une couleur) | `--noir` / `--blanc` | #111014 / #FFFFFF | identiques |

Règles
- Le noir ne remplit jamais une grande surface. Il sert au texte, aux contours, aux étiquettes, aux boutons et à l'élément actif de la navigation.
- Le violet est réservé à quelques éléments forts : l'étiquette « COURS » du logo et la carte « Révision du jour ». Texte blanc dessus (5,05:1). Le sous-titre de la carte est aussi en blanc : le lilas pâle de la maquette (#EDE8FF) n'atteint que 4,2:1.
- Une seule couleur d'action par écran : le noir (le clair en thème sombre). Sur une carte violette ou de matière, le bouton reste noir avec texte blanc dans les deux thèmes.
- Le jaune et le bleu ciel ne servent jamais de couleur de texte sur fond clair.
- Contraste minimal 4,5:1 pour tout texte, 3:1 pour les contours de champs et les icônes utiles.
- Les liens dans le texte sont soulignés.

### Une couleur par matière

Chaque cours porte un champ `matiere` dans `src/donnees/site.json`. La couleur est toujours un fond, avec du texte noir (#111014) dessus, jamais une couleur de texte. Elle ne change pas entre clair et sombre.

| Matière (`matiere`) | Variable | Couleur | Cours |
|---|---|---|---|
| Économie (`economie`) | `--m-economie` | menthe #2FD39A | Économie (B4), Économie générale |
| Marketing (`marketing`) | `--m-marketing` | rose #FF8FB1 | Marketing (C6), La réponse marketing (CG4) |
| Comptabilité et finances (`finances`) | `--m-finances` | jaune #FFD84D | Comptabilité, Les flux financiers (CG5), Finances personnelles (A1), Fiscalab |
| Bureautique et numérique (`numerique`) | `--m-numerique` | bleu ciel #7CCBFF | Excel (DCO E3), Protection des données et droit d'auteur (DCO E1-E2) |
| Entreprise et organisation (`entreprise`) | `--m-entreprise` | lilas #C9BBFF | Les besoins et l'entreprise (CG1 et CG2), L'environnement proche (CG3), Identifier les interfaces (C2), Soutenir l'organisation d'évènements (D1), Gestion du développement professionnel (A1) |
| Par défaut (champ absent ou inconnu) | `--m-autre` | sable #D9D2C5 | Révisions et évaluations (Préqualifiant), cours futurs sans matière |

Contrastes du texte noir : menthe 9,8:1, rose 8,9:1, jaune 13,7:1, bleu ciel 10,7:1, lilas 10,9:1, sable 12,6:1.

- La filière et l'année sont dites par une étiquette noire (« B4 · 3e CFC »), plus par la couleur.
- Les types de ressources (Révision, Entraînement, Jeu…) ont une étiquette neutre : fond blanc (surface en sombre), bordure de l'encre, texte de l'encre. Elle ne se confond pas avec les couleurs de matière.

## Typographie

Une seule famille, **Geist** (Vercel, version 1.10.0, licence SIL Open Font License), servie par le dépôt : `src/polices/geist-variable.woff2` (fichier variable, graisses 100 à 900, jeu latin complet), licence `src/polices/OFL-geist.txt`. Aucune requête vers Google. Material Symbols Rounded reste pour le seul quiz CG1 à CG3.

| Usage | Graisse | Taille | Interligne | Interlettrage |
|---|---|---|---|---|
| Texte courant | 400 | 16 à 17 px | 1.5 | normal |
| Titre principal de l'accueil | 700 | clamp(48px, 6.2vw, 88px) | 1.02 | -0.035em |
| Nom du cours en tête de page | 700 | clamp(60px, 9vw, 120px) | 1.02 | -0.035em |
| Titres de section | 700 | 40 à 48 px (36 px sur téléphone) | 1.02 | -0.035em |
| Noms de cours dans les cartes | 700 | environ 42 px (32 à 42 selon la longueur) | 1.02 | -0.035em |
| Petites étiquettes | 600 | 13 à 14 px, capitales | 1.2 | 0.06 à 0.08em |
| Grands chiffres (série, progression) | 700 | 52 à 190 px | 0.8 | normal |

- Les titres restent en minuscules : jamais de `text-transform: uppercase` sur un titre.
- Seules les petites étiquettes sont en capitales.
- Les grands chiffres de progression sont remplis de couleur (jaune pour la série, menthe pour les ressources faites) avec un contour noir de 2 à 3 px (`-webkit-text-stroke`), comme un autocollant.
- Variables `--f-texte` et `--f-titre` (toutes deux Geist), `--f-code` pour la chasse fixe du système.

## Formes et mouvement

- Cartes arrondies de 22 px (`--r-carte`, entre 20 et 24 px), lignes de liste de 14 px (`--r-ligne`), étiquettes de 7 px (`--r-etiquette`), boutons et onglets en pilule.
- Étiquettes : petits rectangles arrondis légèrement penchés (entre -3 et 3 degrés). Elles sont la signature du site et restent ponctuelles : une ou deux par carte, jamais dans une liste entière, jamais dans la zone d'exercice des ressources.
- La flèche → accompagne les actions (« Commencer → », « Continuer → »).
- Pas de dégradés, pas d'émojis, icônes en SVG au trait (1.8 à 2.5 px).
- Cibles tactiles d'au moins 44 px.
- Durées 120, 220 et 360 ms (`--d-rapide`, `--d-moyen`, `--d-lent`). Ressort (`--ressort`) réservé au petit rebond d'une coche qu'on vient de cocher.
- `prefers-reduced-motion` coupe rebond, pressions et transitions.

## Logo

Le mot « espace » en Geist 700, couleur de l'encre, suivi du mot « COURS » en blanc dans une étiquette violette penchée de -3 degrés. Il est écrit en texte (accessible sous le nom « Espace cours, accueil »).

L'icône de l'onglet et les icônes de l'application (192, 512, 512 masquable, 180 pour iPhone) reprennent l'étiquette violette penchée sur fond papier, avec un « e » blanc dessiné à partir du tracé de Geist (fonction `logo` d'`outils/application.py`, icône d'onglet en SVG dans `src/portail.html`).

## Composants

- **En-tête** clair, fine bordure basse (`--trait`) : logo, navigation (Ma classe, Tous les cours, Jouer), un seul champ de recherche (il ouvre la recherche rapide Ctrl K), bouton de thème, bouton de classe. La page active est une pilule de la couleur d'action à texte clair.
- **Bouton de classe** : pilule menthe à texte noir qui affiche la classe choisie (« 3e CFC ») avec un chevron. Il ouvre la liste des classes ; choisir une classe l'enregistre et ramène à l'accueil. Sans classe : « Choisir ma classe ».
- **Téléphone (≤ 620 px)** : en haut le logo, le bouton de thème et le bouton de classe ; en bas la barre de navigation flottante, blanche, bordée d'un filet, avec Ma classe, Cours, Jouer, Chercher. L'onglet actif est noir.
- **Accueil sans classe** : titre et choix de la classe en six grands boutons (1re AFP, 2e AFP, 1re CFC, 2e CFC, 3e CFC, Préqualifiant).
- **Accueil avec classe**, dans cet ordre : titre « On reprend là où vous en étiez ? » avec l'étiquette de la classe ; carte violette « Révision du jour » (prochaine ressource non faite de la classe, dans l'ordre des cours et des chapitres, bouton noir « Commencer → » ; tout fait : la révision la plus récente) ; carte blanche bordée de noir « Votre série » (grand chiffre jaune, sept jours de la semaine) ; « Vos cours » (une carte par cours, couleur de la matière, étiquette noire, barre de progression). « Derniers ajouts » est retiré de l'accueil (décision de Le K, ne pas le remettre).
- **Révision du jour comptée en cartes (22.12.2026, remplace le titre et la carte décrits ci-dessus)**. La carte violette compte les cartes de flashcards déjà commencées et dues, 20 par jour au plus, les plus anciennes d'abord, avec le détail par cours et environ 20 secondes par carte. Une carte jamais vue ne compte pas. Quand c'est fait, ou quand rien n'est prévu, la carte devient blanche à bord noir (étiquette menthe « Révision du jour, faite » ou jaune « Prochaine étape », la ressource choisie comme avant). À la toute première visite, dix premières cartes sont proposées. Titres : « Bonjour, on révise ? », « On reprend en douceur » (plus de 20 cartes et une semaine d'absence), « C'est fait pour aujourd'hui », « On continue ? », « Par où commencer ? ».
- **Tous les cours** (`#tous-les-cours`) : une section par filière qui a des cours, cartes colorées selon la matière, sans l'étiquette de la filière. La Maturité professionnelle reste masquée tant qu'elle n'a aucun cours.
- **Page introuvable** (`docs/404.html`, gabarit `PAGE_404` dans `outils/construire.py`) et **aperçu des liens partagés** (`src/partage/apercu.png`, balises ajoutées à la construction), 22.12.2026.
- **Jouer** (`#jouer`), cartes blanches de 22 px sans cadre autour, étiquette neutre : mini-jeux de la classe, puis « Au bureau » de la classe, puis les autres classes.
- **Coche « fait »** : vrai bouton de 44 px avec `aria-label` et `aria-pressed`. Vide : rond cerclé d'encre. Fait : rond menthe cerclé d'encre avec un trait de validation noir.

## Page de cours

- Bandeau de la couleur de la matière, texte noir : fil d'Ariane (Ma classe / nom du cours), étiquette noire du code et de la classe, nom du cours en très grand (sans le code entre parenthèses), description, et à droite une carte blanche bordée de noir avec la progression (grand chiffre menthe à contour noir, « / N ressources faites », barre).
- Carte « Prochaine étape », blanche bordée de noir, étiquette jaune penchée : la première ressource non faite du cours dans l'ordre des chapitres, avec le chapitre en sous-titre, bouton noir « Continuer → » (ou « Commencer → » si rien n'est fait). Tout fait : « Tout est fait ».
- Rangée de pastilles des chapitres (pilules au trait noir, l'actif plein), collée sous l'en-tête pendant le défilement.
- Chapitres en cartes blanches : surtitre « Chapitre N · partie N sur M » en vert lisible, titre, compte (« 1 sur 2 » sur pastille menthe, « Fait »), objectif, puis les ressources en lignes (fond papier, étiquette de type neutre, titre, date, coche de 44 px). Un chapitre fait est replié quand le cours en a plus de deux.
- Mode édition et cours archivés : inchangés.

## Pourquoi ça marche (29.12.2026)

Bloc court en bas de l'accueil et page complète à l'adresse `#pourquoi` (`pourquoiCaMarche` et `pagePourquoi` dans `src/portail.html`). N'y écrire que ce que le site fait vraiment et ce qu'une étude citée appuie. Les chiffres 61 % et 40 % viennent de Roediger et Karpicke (2006), l'expérience porte sur des étudiants. Si les rappels des flashcards changent (1, 3, 7, 14 jours), changer aussi ce texte.

## Trouver plus vite (29.12.2026)

- Page de classe : les numéros sous chaque cours ouvrent directement le chapitre (`accesChapitres`), pour les cours aux chapitres numérotés. La série ne s'affiche qu'une fois lancée.
- Page de cours : les chapitres sous le titre, puis la prochaine étape, les autres cours en bas.
- « Nouveau » sur un cours seulement si l'élève l'a commencé.
- « Tous les cours » : filières repliées, celle de la classe ouverte et en premier.
- Chaque activité a son nom et une phrase qui dit à quoi elle sert (`genre`). Un chapitre vise trois étapes, s'entraîner, mémoriser (flashcards), vérifier (mode maîtrise). « Révisions espacées » n'est plus proposé dans aucun chapitre (29.12.2026). Sa page reste en ligne pour les liens déjà donnés, ne pas la supprimer.
- Étiquette de mode (`titreMode`, `etiqMode`) : le mode sort du titre et s'affiche au-dessus, violet pour « Mode maîtrise », contour pour les autres. Les titres de `site.json` gardent la forme « Mode maîtrise, <chapitre> ».

## Ressources

Les pages de `src/ressources/` gardent leur contenu et leur logique. `outils/construire.py` et `outils/couche_ressources.py` leur ajoutent une couche commune, calme :
- barre « ← Espace cours » claire (fond papier, filet bas), logo texte, fine bande de la couleur de la matière en haut ; elle ramène au cours d'origine (`?depuis=<cours>` ajouté par le portail, sinon le premier cours qui cite la page) ;
- Geist à la place des polices sans empattement de la page, titres compris ;
- fond papier, surfaces blanches, boutons noirs en pilule (clairs en sombre) ;
- aucune étiquette penchée dans la zone d'exercice ;
- le thème choisi sur le portail, comme avant (`espace-cours-theme-v1`, `rev_theme`, `revisions-espacees:theme`).

Les couleurs de sens restent (juste en vert, faux en rouge, courbes d'offre et de demande, tuiles du quiz).

## Données de l'élève

Aucune clé existante ne change (classe, coches, récents, sauvegarde, thème, visites). Une seule clé nouvelle :
- `espace-cours-serie-v1` : liste des jours (AAAA-MM-JJ, 60 au plus) où l'élève a travaillé, sur l'appareil seulement. Depuis le 23.12.2026, un jour compte après trois minutes de travail (`espace-cours-travail-v1`, page visible et action depuis moins de 45 secondes), une séance de flashcards finie, une ressource cochée ou l'ouverture d'un autre site, qui ne se mesure pas. Les jours déjà enregistrés restent. Écrite par le portail et par la barre commune des ressources. Comprise dans « Transférer ma progression » (les jours s'additionnent).
- **Parcours par chapitre (23.12.2026)**. En lecture, un chapitre est une suite d'étapes numérotées, dans l'ordre Comprendre, S'entraîner, Mémoriser, Vérifier. L'étape se déduit du type de ressource et de la page (`rangEtape` dans src/portail.html), rien n'est à saisir. Les révisions espacées à côté de flashcards et les remédiations passent « En complément » et ne comptent pas dans l'avancement. La durée (champ `duree`) remplace la date. Sur téléphone, seul le chapitre en cours est ouvert.
- **Outils pour toutes les classes (23.12.2026)**. Un cours qui porte un `onglet` (Fiscalab) a une carte de la couleur de sa matière sur la page Jouer. Elle ouvre directement l'outil. Le bas de page porte quatre grandes cartes, Fiscalab, « Débit ou Crédit ? » (ex-TaCompta), Œconomia et Philosophia (`AUTRES_SITES`, deux par ligne), aux couleurs de chaque site : jaune #FFD84D, vert canard #0B6E5F en texte blanc, lilas #C8C2E8 en texte vert #1E5A43, bleu nuit #24366B en texte blanc. La phrase « Votre progression reste sur cet appareil » en a été retirée à la demande de Le K.
- `espace-cours-rdj-v1` : séance du jour (date, cartes prévues et faites par page de flashcards). Écrite par l'accueil et par les pages de flashcards, valable la journée seulement, hors transfert de progression.

## Application installable et transfert

Inchangés dans leur fonctionnement (voir l'historique dans `rapports/maquettes/carnet-vif-DESIGN.md`). Fond de l'application et écran de démarrage #F5F2EC, nouvelles icônes.

## Ce qu'on s'interdit

Traceurs, polices ou scripts chargés d'un autre site, dégradés, émojis, couleurs vives en grand aplat derrière du texte long, texte jaune ou bleu ciel sur fond clair, titres en capitales, étiquettes penchées en série, animations qui récompensent artificiellement, tiret cadratin.

## Entraînements de comptabilité (27.12.2026)

Trois pages, `entrainement-comptes-debit-credit`, `entrainement-charges-et-produits` et `entrainement-journal-et-cloture`, partagent le même moteur et le style des flashcards. Seul le bloc `#ec-data` change. Les étapes sont des classements (`tri`), des écritures (`op`, comptes au débit et au crédit) ou des calculs (`num`). Les soldes, totaux, résultats et explications sont calculés à partir des écritures, jamais saisis à la main. Séries du plus guidé au plus autonome, deux essais par étape, grand livre en T toujours disponible.

La page `entrainement-salaire-budget-endettement` reprend ce moteur avec trois ajouts, une question à choix (`qcm`, bonne réponse en premier dans les données, ordre mélangé à l'écran), un calcul à réponse fixe (`v` et `detail`) et un tableau affiché avec la question (`doc`). Les taux de cotisation y figurent dans l'énoncé, à revoir chaque année en janvier.
