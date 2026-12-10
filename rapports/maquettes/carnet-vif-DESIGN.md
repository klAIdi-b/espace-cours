# DESIGN.md, charte « Carnet vif »

Validée par Le K le 08.12.2026. Ce fichier fait foi pour la charte graphique du site Espace cours (portail et barre commune des ressources). Détails et raisons dans `rapports/maquettes/direction-artistique.md`.

## Idée

Un carnet de cours sur papier chaud, écrit à l'encre. Chaque filière a sa couleur. La menthe signale ce qui est fait, toujours cerclée d'encre. En sombre, le citron sert à agir.

Thème par défaut (décision de Le K, 10.12.2026) : clair pour tout le monde, quel que soit le réglage de l'appareil. Le sombre s'obtient seulement par le bouton de thème, et ce choix est gardé (`espace-cours-theme-v1`). Sur les ressources, la couche commune enregistre « clair » au premier passage, pour que les pages qui lisent elles-mêmes `rev_theme` ou le réglage de l'appareil restent en clair. Deux pages gardent leur propre ambiance : le quiz CG1 à CG3 (toujours sombre) et Fiscalab (toujours clair).

## Couleurs

Toutes les couleurs passent par des variables CSS déclarées dans `src/portail.html` (couche « Carnet vif, étape 1 »). Ne pas coder une couleur en dur ailleurs.

| Rôle | Variable | Clair | Sombre |
|---|---|---|---|
| Fond de page | `--fond` | #F7F4EE | #121116 |
| Surface (cartes, listes) | `--surface` | #FFFFFF | #1C1B22 |
| Surface 2 (puces, pistes) | `--surface-2` | #EFEBE3 | #26252E |
| Texte | `--encre` | #16151C | #F4F2EC |
| Texte secondaire | `--doux` | #5C5A66 | #A8A6B2 |
| Filet | `--trait` | #E4DFD5 | #2E2D37 |
| Contour des champs | `--trait-champ` | #8A8794 | #6E6C78 |
| Action principale | `--action` / `--sur-action` | #16151C sur #F7F4EE | #C8F23C (citron) sur #121116 |
| Fait, réussi | `--signal` + `--contour-signal` | #B4F5CB cerclé #16151C | #B4F5CB |
| Texte « fait », « nouveau » | `--signal-texte` | #1F6B45 | #B4F5CB |
| Focus clavier | `--focus` | #16151C | #C8F23C |

Couleurs de filière (vive pour les repères et les étiquettes de classe, pâle pour le fond des cartes). Le texte posé sur une couleur vive est toujours l'encre #16151C.

| Filière | Vive | Pâle clair | Pâle sombre |
|---|---|---|---|
| Préqualifiant | `--f-pre` #FF9466 | `--p-pre` #FFE7DB | #33261F |
| AFP | `--f-afp` #A99BFF | `--p-afp` #EDEAFF | #2A2640 |
| CFC | `--f-cfc` #3FD0B0 | `--p-cfc` #DDF7F0 | #1D332E |
| Maturité | `--f-mat` #FFC94A | `--p-mat` #FFF2CC | #352E1A |
| Ressources communes | `--f-res` #6CC4FF | `--p-res` #E1F2FF | #1D2C3A |

Règles
- La menthe signal (teinte 141°, très claire) ne se confond pas avec le vert CFC (167°, plus soutenu) parce qu'elle porte toujours un contour d'encre de 2 px et, sur les coches, un trait de validation.
- Les liens dans le texte sont soulignés, puisqu'ils ont la couleur de l'encre.
- Une seule couleur d'action par écran.

## Typographie

Polices servies par le dépôt (`src/polices/`, copiées dans `docs/polices/` à la construction). Aucune requête vers Google.

- Titres : Bricolage Grotesque, 800, interlettrage −0,02 em (`--f-titre`).
- Texte : Atkinson Hyperlegible Next, 400 et 700, corps 17 px (`--f-texte`).
- Code : police à chasse fixe du système (`--f-code`).

Licences SIL Open Font License, fichiers `OFL-*.txt` à côté des polices. L'icône du quiz CG1 à CG3 utilise un extrait de Material Symbols Rounded (11 pictogrammes, licence Apache 2.0).

## Formes et mouvement

- Rayons : 12 px pour les commandes (`--r-manip`), 20 px pour les cartes (`--r-bloc`), 28 px pour les grands blocs et fenêtres (`--r-feuille`), pilule pour les boutons et onglets.
- Cibles tactiles d'au moins 44 px.
- Durées 120, 220 et 360 ms (`--d-rapide`, `--d-moyen`, `--d-lent`). Ressort (`--ressort`) réservé au petit rebond d'une coche qu'on vient de cocher.
- `prefers-reduced-motion` coupe rebond, pressions et transitions.

## Logo

Piste A, le carnet à signet. Carnet d'encre arrondi, signet menthe, deux lignes de texte couleur papier. En sombre, le carnet devient clair et les lignes sombres. Fonction `logoCarnet()` dans le portail, icône d'onglet en SVG dans l'en-tête, même dessin dans la barre des ressources.

## Composants

- En-tête : papier translucide, logo, onglets de filière en pilules (l'onglet actif est plein, couleur d'action).
- Téléphone (≤ 620 px) : barre d'onglets en bas, flottante (Accueil, Ma classe, Jouer ou Au bureau, Chercher). En haut, les filières tiennent sur une ligne qu'on fait glisser.
- Accueil : « prochain pas » de la classe sur une grande carte menthe cerclée d'encre.
- Cartes de cours : fond pâle de la filière, étiquette de classe en pilule vive.
- Coche « fait » : rond cerclé, menthe et trait d'encre une fois fait.

## Page de cours (08.12.2026)

- Carte « Votre prochain pas » sous le titre : anneau d'avancement (caché sous 480 px), titre de la prochaine ressource, « Chapitre N sur M · titre · type », bouton d'encre « Continuer » ou « Commencer ». Tout fait : carte blanche cerclée « Tout est fait ». Mention « Coches gardées sur cet appareil seulement ».
- Chapitres : cartes blanches avec, dans l'en-tête, un rond d'état (vide, à moitié, menthe coché), « Chapitre N sur M », le titre et le compte (« 1 sur 3 » ou « Fait »). L'en-tête est un bouton qui replie ou rouvre le chapitre. Un chapitre fait est replié d'office quand le cours en a plus de deux ; celui qu'on vient de finir reste ouvert tant qu'on reste sur le cours. Le chapitre en cours est cerclé d'encre et porte « Vous en êtes ici ».
- Ressource suivante : contour d'encre et étiquette « Prochain ». Chaque type a une icône en plus de son libellé (cours, exercice, ticket, quiz, révision, remédiation, document, lien, vidéo).
- Révisions : sous le titre, une rangée de segments et une phrase lue dans l'enregistrement de la page, jamais écrite. Révisions à thèmes : « N thèmes réussis sur M » (menthe plein = thème réussi, menthe partiel = meilleur score). Révisions espacées (révisions compactes) : « N questions acquises sur M », un segment par thème, avec la règle de la page (une question est acquise après trois jours réussis, le thème « plus » ne compte pas). Les clés et formats sont relevés à la construction (`outils/couche_ressources.py`, fonctions `descripteur` et `descripteur_espacees`).
- Sommaire (≥ 1180 px) : même rond d'état, titre et compte, chapitre visible cerclé. En dessous de 1180 px : bandeau collant de pilules « Ch. N » avec le rond d'état, sous l'en-tête (ou tout en haut sur téléphone), l'actif en couleur d'action.
- Mode édition et cours archivés : inchangés.

## Ressources

Les pages de `src/ressources/` gardent leur propre design. `outils/construire.py` leur ajoute une couche commune, sans toucher leur logique ni leurs clés d'enregistrement :
- la barre « ← Espace cours » aux couleurs du carnet, avec un bouton de thème quand la page sait passer en sombre et n'a pas déjà le sien ;
- les polices du site à la place des polices sans empattement de la page ;
- le thème choisi sur le portail (`espace-cours-theme-v1`), repris des anciens réglages `rev_theme` et `revisions-espacees:theme` s'il n'existe pas encore, puis tenu à jour dans les trois clés.

Depuis le 08.12.2026, `outils/couche_ressources.py` ajoute aussi une couche de couleurs par famille de gabarit. La famille se reconnaît aux variables de la page ; chacune de ses variables reçoit le rôle correspondant du carnet, en clair et en sombre.

| Famille | Pages | Reconnue à |
|---|---|---|
| Au bureau | 24 | `--bleu --bulle --ligne` |
| Révisions compactes | 13 | `--he --pr --so` |
| Révisions à thèmes, ateliers, fonctions Excel | 15 | `--heading --primary --soft` |
| Mini-jeux | 3 | `--juste --faux --segment` |

Rôles : fond papier, surfaces blanches, encre et texte doux, action d'encre (citron en sombre) avec son texte, juste en vert (`#1F6B45` sur `#DDF5E6`, 5,6:1), faux en rouge (`#B3261E` sur `#FCE8E6`, 5,6:1), en sombre `#B4F5CB` et `#F2A099`. Titres en Bricolage. Un texte blanc posé en dur sur une couleur d'action prend la couleur prévue sur l'action. Le bouton de suivi (Google Forms, ouvert seulement au clic) passe de blanc sur orange (3,4:1) à l'encre du carnet. Toutes les pages déclarent `lang="fr"`.

Révisions à thèmes, en plus : en-tête réduit pendant une série, barre « Thèmes » collante, boutons en pilule de 48 px, actions collées en bas sur téléphone, bouton « Commencer » nommé avec son thème pour les lecteurs d'écran, bilan « N thèmes réussis sur M » au-dessus des tuiles (lecture seule).

Pendant une série (11 pages, étape 8) : sous la barre du thème, les étapes « Rappel, Exercices, Résultat » (l'étape faite est cochée menthe, l'étape en cours est pleine) et une piste par question. Piste juste : menthe cerclée d'encre. Piste fausse : hachures rouges, donc sombre. Question en cours : plus haute, pleine d'encre. Dessous, « N justes, M à revoir ». Les réponses se distinguent sans la couleur : juste a un trait plein d'encre et une pastille menthe cochée, faux a un trait rouge tireté et une pastille rouge foncé marquée d'une croix ; l'encadré de correction reprend la même pastille devant « Bonne réponse » ou « À revoir ». Le script lit seulement ce que la page affiche (« Question N sur M », encadré juste ou faux) : aucune ligne des pages n'est modifiée, rien n'est enregistré.

Pages uniques (étape 8) : sept pages reçoivent aussi les couleurs du carnet, chacune avec sa table (`PAGES_UNIQUES`) : Biens, rareté et prix ; Offre, demande et prix ; Histoire économique ; Planifier un petit événement (bandeaux en papier foncé, jamais en aplat vif) ; Révisions espacées ; Révision données et sécurité (les variables jaunes et de surlignage, vides en clair, reçoivent une valeur) ; Fiscalab (clair seulement, la page n'a pas de thème sombre). Les couleurs qui portent un sens restent : courbes d'offre et de demande, stock et acheteurs. Laissé tel quel : le quiz CG1 à CG3, quiz de projection en sombre dont les quatre couleurs de réponse servent au jeu ; il garde `lang="fr"` et la police du site.

Étape 9 (09.12.2026), couche commune de toutes les ressources (`CSS_COMMUN` et `SCRIPT_COMMUN` dans `outils/couche_ressources.py`) :
- les questions « Associer » et leurs listes ne dépassent plus l'écran (`.stage-body`, `.rows`, `select` limités à la largeur) ;
- texte courant d'au moins 16 px, paragraphes limités à environ 70 caractères (`max-width:70ch`) ;
- bord des champs au trait de champ (`#8A8794` en clair, `#7E7C88` en sombre, au moins 3:1) ;
- une zone d'annonce lit à voix haute la correction qui apparaît ; le focus revient sur la correction après un clic au clavier ; les niveaux de titres sont rétablis ; les boutons identiques sont nommés avec leur carte ;
- réponse fausse dans les révisions à thèmes : « Faux. Réponse attendue : … » ;
- quiz CG1 à CG3 : tuiles de réponse assombries pour que le texte blanc atteigne 4,5:1 (`#C2410C`, `#1F6FAE`, `#1E7A70`, le violet ne change pas), bouton « Question suivante » en encre, pas de chronomètre en mode « S'entraîner sans code » ;
- graphique du cycle conjoncturel : quatre vrais boutons de phase sous le dessin (`.zb`, `aria-pressed`) ;
- offre et demande : « juste » ou « faux » écrit en plus de la couleur.

## Application installable (09.12.2026)

Générée par `outils/construire.py` (module `outils/application.py`), coupée par `"application": false` dans `outils/config.json` (le site publie alors un service worker qui se désinscrit et vide ses copies).
- Icône : le carnet d'encre au signet menthe sur fond papier `#F7F4EE` (192, 512, 512 masquable, 180 pour iPhone). Écran de démarrage fond papier.
- Invitation sur l'accueil dès la deuxième visite, carte au trait d'encre : bouton « Installer » quand le navigateur le permet, trois gestes sur iPhone avec la note sur la progression séparée, « Non merci » enregistré dans `espace-cours-ecran-accueil-masque-v1`. Visites comptées dans `espace-cours-visites-v1` (une par session, sur l'appareil seulement).
- Hors connexion : bandeau « Hors connexion » sous l'en-tête, pastille verte « Hors connexion » sur les ressources gardées, page « Pas encore sur cet appareil » pour une ressource jamais ouverte, avec la liste de celles qui sont disponibles.
- Nouvelle version : carte flottante « Nouvelle version disponible » avec « Actualiser » et « Plus tard », seulement si la page affichée est plus ancienne que la version installée. Le réseau passe toujours d'abord.

## Transférer ma progression (09.12.2026, étape 11)

Page `#ma-progression`, ouverte par « Transférer ma progression » en bas de chaque page et par l'invitation iPhone. Trois cartes blanches au trait fin : « 1. Créer un code sur cet appareil », « 2. Coller un code sur cet appareil », « Revenir en arrière » (seulement après un import).
- Code `EC1.<données>.<empreinte>` : version, contrôle d'intégrité, texte seul. Copier ou enregistrer dans un fichier `.txt`.
- Liste blanche explicite des clés (`TRANSFERT` dans `src/portail.html`) : coches, récents, classe, thème, et la progression de chaque ressource. Jamais les clés de l'enseignant, ni la sauvegarde du mode édition, ni une clé étrangère. Une nouvelle ressource qui enregistre une progression ajoute sa clé à cette liste.
- Import : aperçu (ajouté, complété, remplacé, inchangé), puis « Confirmer l'import ». Coches et récents s'additionnent, chaque question des révisions garde son meilleur résultat, chaque carte des révisions espacées la plus travaillée, classe et thème déjà choisis sont gardés. L'état d'avant est gardé dans `espace-cours-avant-import-v1` pour « Annuler le dernier import ».
- Code abîmé : encadré au trait rouge « Import impossible. » avec la cause et quoi faire, champ marqué `aria-invalid`.

Compteur de l'accueil : « N pages d'exercices en ligne, dont X mini-jeux et Y pour Au bureau ». Chaque page compte une fois (exemple guidé et exercice d'Au bureau compris), rien de caché n'est compté.

## Artefact claude.ai (09.12.2026, étape 13)

L'accueil de l'artefact « Espace cours commerce » (`src/portail_artefact.html`) prend l'apparence « Carnet vif », au plus près du site GitHub. Apparence seulement : navigation, liens (`liens_dans_artefact` à `"claude"`), clés d'enregistrement et mode édition ne changent pas.
- Feuille : le bloc « Carnet vif, étape 1 » de `src/portail.html` est repris tel quel à la fin de la feuille de l'artefact (couleurs claires et sombres, onglets en pilules, boutons, cartes aux couleurs de la filière, coche menthe, accueil, page de cours). En plus, les chapitres de la page de cours deviennent des cartes blanches au trait fin, comme sur GitHub. La navigation au pouce (barre d'onglets en bas) et la page de cours avec « Votre prochain pas » restent propres au site GitHub.
- Polices : l'artefact est un seul fichier, Bricolage Grotesque et Atkinson Hyperlegible Next y sont intégrées en base64 (environ 150 ko). Plus aucune requête vers Google Fonts, ni à l'ouverture ni dans la page republiée depuis le mode édition (`construireDocument`).
- Logo : le carnet à signet (`logoCarnet()`) remplace l'initiale dans l'en-tête et l'onglet « Tous les cours ».
- Une couleur par filière (`stylesFiliere`), comme sur GitHub. Barre du navigateur couleur papier.
- Mode édition : bandeau « Modifications non publiées » et ses boutons gardent leurs couleurs d'avant (jaune brouillon), avec la forme des boutons du carnet.

## Ce qu'on s'interdit

Traceurs, polices ou scripts chargés d'un autre site, couleurs vives en grand aplat derrière du texte long, animations qui récompensent artificiellement, tiret cadratin.
