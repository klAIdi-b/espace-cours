# Direction artistique « Carnet vif »

Proposition de l'agent createur-web pour le site GitHub d'Espace cours, 8 décembre 2026. Étapes 1 à 3 de la méthode seulement. Rien n'est encore implémenté dans `src/`.

Version 2, après les retours de Le K (8 décembre 2026). Direction validée avec quatre changements. Le signal passe du vert citron à une menthe douce, les couleurs de filière restent inchangées, les boutons principaux restent citron en mode sombre, un vrai logo est proposé (voir `pistes-logo.html`).

Maquettes à ouvrir sur téléphone ou ordinateur (double-clic, aucun serveur nécessaire)
- `maquette-portail.html`, l'application (accueil, cours, jeux, recherche, choix de la classe, réglages)
- `maquette-ressource.html`, une page de ressource habillée dans la même identité (barre de retour, révision, carte mémoire, question)
- `pistes-logo.html`, trois pistes de logo en clair et en sombre, du favicon de 16 px au grand format

## 1. État des lieux

Captures faites avec le navigateur intégré, sur la version en ligne (https://klaidi-b.github.io/espace-cours/), aux formats 390 × 844, 360 × 740 et 1366 × 768, en clair et en sombre. Playwright n'est pas installé dans le dépôt. Le serveur local sur `docs/` a bien été lancé puis arrêté, mais le navigateur intégré recevait la page tronquée (connexion coupée en cours de chargement, script arrêté vers 194 ko), ce qui donnait une page blanche. Le même incident s'est reproduit avec les maquettes. Cause trouvée ensuite, le petit serveur de Python répond par défaut dans une ancienne version du protocole web, et le navigateur intégré coupait les fichiers au-delà d'environ 64 ko. Avec `python -m http.server --protocol HTTP/1.1`, tout se charge. Les prochaines captures pourront donc se faire sur `docs/` en local. La version en ligne, construite à partir du même contenu, a donc servi de base. Ce défaut vient de l'outil de capture, pas du site (le script du portail se vérifie sans erreur avec Node).

Ce qui marche déjà et qu'il faut garder
- La structure est solide. Classes sur l'accueil, fil d'Ariane, « Commencer » sur la page de cours, avancement, recherche, mode sombre complet, cibles de 44 px.
- Les contenus sont riches (révisions espacées, mini-jeux à étoiles, scénarios Au bureau, Fiscalab).

Ce qui fait daté, scolaire ou générique
1. **Une identité d'intranet.** Bandeau bleu marine plein, fond gris bleuté, cartes blanches à bord gris, arrondis de 4 à 8 px. C'est propre mais c'est l'apparence d'un outil administratif, pas d'une application que l'on a envie d'ouvrir.
2. **La navigation est en haut, sur deux lignes de boutons encadrés** (Préqualifiant, AFP, CFC, Maturité, Ressources, Au bureau, Fiscalab). Sur téléphone, sept boutons de même poids occupent le premier écran et sont hors de portée du pouce. L'élève doit connaître le mot « filière » pour s'y retrouver.
3. **Aucun signe de couleur par classe ou par matière.** Toutes les cartes se ressemblent. L'étiquette de classe est écrite en police à chasse fixe grise (`Préqualifiant (DC)`), qui fait code informatique.
4. **L'accueil ne parle pas à l'élève.** Le premier écran est un texte d'accueil et une grille de classes. « Mon prochain pas » n'apparaît qu'après le choix d'une classe et reste discret.
5. **Les ressources ne suivent pas le portail.** Elles mélangent Arial (une quarantaine de déclarations dans `src/ressources/`), Source Sans 3 et des polices système, avec des bandeaux bleus et des boutons orange différents d'une page à l'autre. Chaque page garde aussi son propre réglage de thème (par exemple `rev_theme`), indépendant de `espace-cours-theme-v1`.
6. **Polices chargées chez Google** à chaque visite (`fonts.googleapis.com`). Pas de traceur, mais une requête vers un tiers et un délai sur téléphone en données mobiles.

## 2. Références retenues

Aucune marque, aucun personnage, aucun logo n'est repris. Ce sont des principes observés dans des applications et des sites que les 15 à 25 ans utilisent ou que le design primé met en avant.

- **Applications d'apprentissage des langues et de musique.** Un seul gros bouton « continuer » en haut de l'accueil, la suite logique est choisie pour l'élève. Retenu sous la forme de la carte « Votre prochain pas ».
- **Applications de sport et de santé.** Anneaux de progression, semaine résumée en sept points. Retenu, mais sans série qui se brise ni message culpabilisant (règle non négociable). La semaine compte ce qui a été fait, jamais ce qui manque.
- **Réseaux sociaux et messageries.** Barre d'onglets en bas, quatre entrées au maximum, feuilles qui montent du bas pour les choix (classe, réglages), retours visuels au toucher. Retenu tel quel.
- **Outils numériques récents à typographie affirmée.** Grands titres serrés, fond papier légèrement chaud plutôt que blanc pur, une seule couleur signal très vive réservée à l'essentiel, noir profond pour les boutons. Retenu comme socle de l'identité.
- **Sites éducatifs primés (catégorie Education des Webby Awards, par exemple).** Peu d'éléments par écran, une idée par bloc, couleur au service du classement. La liste exacte des lauréats 2026 n'a pas pu être vérifiée en détail, elle n'est donc pas citée plus avant.
- **Lisibilité.** La police de texte proposée, Atkinson Hyperlegible Next (Braille Institute, licence libre OFL, 2025), distingue nettement b et d, p et q, I, l et 1. Elle a été conçue pour les personnes malvoyantes. Son effet sur la dyslexie est souvent affirmé mais n'a pas été démontré par une étude trouvée, il n'est donc pas promis ici. Les recommandations générales de lisibilité sont suivies (pas d'italique pour le texte courant, interligne 1,5, fond légèrement teinté, lignes de 70 caractères au plus).

Sources consultées
- https://winners.webbyawards.com/winners/websites-and-mobile-sites/general-desktop-mobile-sites/education
- https://en.wikipedia.org/wiki/Atkinson_Hyperlegible
- https://www.nngroup.com/articles/usability-of-websites-for-teenagers/ (déjà citée dans le contexte du projet)

## 3. La direction

**En une phrase.** Un carnet de travail vivant, papier chaud et encre profonde, une couleur vive par filière pour se repérer d'un coup d'œil, une menthe douce cerclée d'encre réservée à ce qui fait avancer (le prochain pas, une réussite, un chapitre terminé).

Pourquoi
- Le papier chaud et l'encre noire donnent une base calme et très lisible, loin du bleu administratif, sans tomber dans les dégradés violets des sites générés.
- Les couleurs par filière répondent au besoin numéro un des élèves (trouver vite *sa* classe) et rendent le site gai sans le rendre bruyant.
- Une seule couleur signal, rare, garde sa force. Quand elle apparaît, c'est qu'il y a quelque chose à faire ou à fêter.

### Palette

Clair

| Rôle | Valeur | Usage | Contraste |
|---|---|---|---|
| fond | `#F7F4EE` | fond de page, papier chaud | |
| surface | `#FFFFFF` | cartes | |
| surface-2 | `#EFEBE3` | zones secondaires, champ de recherche | |
| encre | `#16151C` | texte, boutons principaux (fond) | 16,5 sur fond |
| doux | `#5C5A66` | texte secondaire, dates | 6,2 sur fond |
| trait | `#E4DFD5` | séparateurs décoratifs | |
| trait-fort | `#8A8794` | bord des champs et des cases | 3,2 sur fond (seuil 3) |
| signal | `#B4F5CB` menthe douce | fond du prochain pas, coches faites, points de la semaine, « Chapitre terminé », bonne réponse | encre dessus 14,6 |
| contour-signal | `#16151C` | contour de 2 px de tout élément signal | |
| signal-texte | `#1F6B45` | texte « Nouveau », réussites | 5,9 sur fond, 6,5 sur blanc |
| action | `#16151C` | boutons principaux, onglet actif | texte `#F7F4EE` dessus 16,5 |
| danger | `#B3261E` | erreurs | |

Sombre

| Rôle | Valeur | Contraste |
|---|---|---|
| fond | `#121116` | |
| surface | `#1C1B22` | |
| surface-2 | `#26252E` | |
| encre | `#F4F2EC` | 16,8 sur fond |
| doux | `#A8A6B2` | 7,8 sur fond, 7,1 sur surface |
| trait-fort | `#6E6C78` | 3,7 sur fond |
| signal | `#B4F5CB` | mêmes usages qu'en clair, texte `#121116` dessus (15,1), 15,1 sur fond |
| signal-texte | `#B4F5CB` | 15,1 sur fond, 13,7 sur surface |
| action | `#C8F23C` citron | boutons principaux, onglet actif, contour de focus, texte `#121116` dessus (14,5) |

Couleurs de filière (identiques en clair et en sombre, toujours avec l'encre foncée `#16151C` posée dessus, jamais en texte sur fond clair)

| Filière | Vif | Teinte claire | Teinte sombre | Encre sur le vif |
|---|---|---|---|---|
| Préqualifiant | `#FF9466` corail | `#FFE7DB` | `#33261F` | 8,4 |
| AFP | `#A99BFF` lilas | `#EDEAFF` | `#2A2640` | 7,6 |
| CFC | `#3FD0B0` menthe | `#DDF7F0` | `#1D332E` | 9,4 |
| Maturité | `#FFC94A` soleil | `#FFF2CC` | `#352E1A` | 11,8 |
| Ressources communes | `#6CC4FF` ciel | `#E1F2FF` | `#1D2C3A` | 9,5 |

La couleur n'est jamais le seul indice. La filière est toujours écrite, le type de ressource a une icône et un mot.

### Pourquoi cette menthe, et comment elle reste distincte du CFC

La menthe CFC (`#3FD0B0`) et sa teinte (`#DDF7F0`) restent telles quelles. La menthe signal s'en sépare de trois façons à la fois.
1. **Teinte.** Elle tire vers le vert (141° sur le cercle des couleurs), le CFC tire vers le turquoise (167°).
2. **Valeur.** Elle est beaucoup plus claire que le CFC vif (rapport 1,55 entre les deux) et plus saturée que la teinte CFC.
3. **Traitement.** Un élément signal porte toujours un contour d'encre de 2 px et, pour les coches et les points, une coche dessinée. Les couleurs de filière, elles, sont toujours des aplats sans contour.

Le troisième point compte le plus. Sur une page de cours CFC, la teinte de fond et la menthe signal ne se distingueraient pas assez par la seule couleur (rapport 1,11). Le contour d'encre et la coche font la différence, ce qui règle aussi l'exigence de contraste des composants (WCAG 1.4.11). L'état « fait » est porté par la coche encre sur menthe (14,6) et non par la couleur seule.

### Mode sombre, citron et menthe ensemble

Le citron des boutons sombres et la menthe signal restent cohérents par les rôles. Le citron dit « agir », la menthe dit « c'est fait ». Ils ne se touchent jamais directement. Dans la carte menthe du prochain pas, le bouton reste encre.

Une réserve tout de même. En sombre, deux verts vifs voisinent (onglet actif citron et coches menthe, bouton « Je savais » citron et bonne réponse menthe). Ils se distinguent bien par la teinte, mais l'œil voit « deux verts ». Et le citron n'existe plus qu'en mode sombre, l'identité diffère donc un peu d'un thème à l'autre. Si Le K le ressent à l'usage, l'alternative la plus simple est un bouton sombre blanc cassé (`#F4F2EC`, texte `#121116`, 16,8), le citron restant pour le contour de focus.


### Typographie

- Titres, **Bricolage Grotesque** (OFL), graisses 600 et 800, interlettrage légèrement serré (−0,02 em). Grotesque expressive, contemporaine, avec du caractère dans les grandes tailles.
- Texte et interface, **Atkinson Hyperlegible Next** (OFL), 400 et 700. Taille de base 17 px sur téléphone, interligne 1,5.
- Aucune police à chasse fixe pour l'interface (les codes du plan d'études passent en petites capitales de la police de texte).
- Repli système `system-ui, "Segoe UI", Roboto, sans-serif`. Jamais Arial.
- Échelle 13, 15, 17, 20, 24, 32, 40 px.
- Dans le site final, les fichiers woff2 seront copiés dans le dépôt (environ 120 ko pour les quatre fichiers utiles) et servis depuis GitHub, plus aucune requête vers Google. **Les maquettes, elles, chargent ces deux polices depuis Google Fonts** pour rester un seul fichier. Sans connexion, elles s'affichent avec la police système.

### Formes

- Arrondis généreux. 12 px pour ce qui se manipule (champs, boutons carrés), 20 px pour les cartes, 28 px pour les feuilles qui montent du bas, pilule pour les boutons d'action et les filtres.
- Pas d'ombre grise diffuse. Les cartes se détachent par le contraste papier blanc sur papier chaud. Une ombre nette n'apparaît que sur ce qui flotte (barre d'onglets, feuille).
- Icônes au trait de 2 px, extrémités arrondies, dessinées dans la page (aucune bibliothèque externe).
- Signe distinctif, l'anneau de progression aux couleurs de la filière, présent sur chaque carte de cours.

### Mouvement

- Durées 120 ms (toucher), 220 ms (changement d'écran), 360 ms (célébration). Courbe de sortie douce, petit ressort seulement pour les récompenses.
- Toucher, le bouton s'enfonce légèrement (échelle 0,97).
- Changement d'écran, fondu enchaîné court grâce aux transitions de vue du navigateur, sans bibliothèque.
- Récompenses, la coche se remplit en menthe avec un léger rebond, un chapitre terminé fait apparaître un bandeau « Chapitre terminé » et une petite gerbe de points. Rien qui bloque ou retarde.
- Réglage « réduire les animations » respecté partout, il ne reste alors que des changements instantanés.

### Ton

- Vouvoiement, phrases courtes, verbe en premier sur les boutons (« Commencer », « Reprendre », « Jouer », « Réviser »). Les deux premiers mots doivent suffire (profil Aylin).
- On dit « votre classe » plutôt que « filière » sur l'accueil.
- On félicite sobrement ce qui est fait, on ne relève jamais ce qui manque. Pas de compte à rebours, pas de classement entre élèves.

### Principes

1. **Le pouce d'abord.** Tout ce qui sert souvent est dans la moitié basse de l'écran, onglets en bas, feuilles qui montent.
2. **Une décision par écran.** L'accueil répond à « que dois-je faire maintenant ». Le reste est à un geste.
3. **La couleur classe, la menthe récompense, l'encre agit (le citron en sombre).**
4. **Rapide sur un petit téléphone.** Pas de framework côté élève, polices limitées à quatre fichiers, aucune image lourde.
5. **Accessible sans compromis.** WCAG 2.2 AA, contour de focus épais (3 px, encre en clair, citron en sombre), cibles de 44 px, textes agrandissables à 200 %.

### Logo

Trois pistes originales dans `pistes-logo.html`, chacune en clair et en sombre, en grand, en icône d'écran d'accueil, avec le nom et aux tailles réelles de favicon (16 et 32 px).
- **A, le carnet à signet (recommandée).** Un carnet arrondi, deux lignes d'écriture, un signet menthe. Le signet dit « vous vous étiez arrêté ici », exactement ce que fait le prochain pas. Silhouette la plus nette à 16 px, et la menthe y occupe un seul endroit, comme dans l'interface.
- **B, le e qui avance.** Un e minuscule dont la barre devient une flèche menthe. Plus typographique, mais la flèche s'amincit aux petites tailles.
- **C, les marches.** Un escalier qui monte vers un point menthe. Parle de progression, mais plus abstrait et proche des icônes de graphique.

La piste A est intégrée aux maquettes (en-tête, barre des ressources, favicon). En sombre, le carnet passe en blanc cassé et les lignes en encre, le signet reste menthe. Le logo est dessiné en SVG dans la page, aucun fichier ni service externe.

## 4. Ce que montrent les maquettes

`maquette-portail.html`
- Accueil, carte menthe « Votre prochain pas » calculée sur la classe choisie, semaine en sept points, cours de la classe avec anneau de progression, mises en ligne récentes, raccourcis Mini-jeux et Au bureau, mise en avant de Fiscalab.
- Page de cours, bandeau à la couleur de la filière, bouton « Continuer », chapitres repliables, coche animée, bandeau « Chapitre terminé ».
- Onglet Cours, toutes les classes regroupées par filière.
- Onglet Jouer, mini-jeux et scénarios Au bureau de la classe.
- Onglet Chercher, recherche tolérante aux fautes et aux accents (essayer « bilen », « exel », « assurance »).
- Feuille « Votre classe » et feuille « Réglages » (thème automatique, clair, sombre).
- Contenu réel de `site.json`, sans aucun chapitre masqué, cours archivé, quiz Kahoot enseignant ni chapitre vide. La progression est fictive et rangée sous une clé propre à la maquette (`maquette-carnet-vif-v1`), sans toucher aux clés des élèves.

`maquette-ressource.html`
- Nouvelle barre « ← Espace cours » et en-tête de ressource dans la même identité.
- Écran d'accueil de la révision « Révisions, contexte économique » (B4, chapitre 16), trois cartes mémoire réelles et une question à choix réelle, avec retour immédiat.

## 5. Suite proposée après validation (étape 4, non commencée)

1. Copier les polices dans le dépôt et poser les variables de couleur dans `src/portail.html` (nouveau bloc daté).
2. Barre d'onglets en bas et feuilles, en gardant toutes les adresses `#…` actuelles.
3. Accueil « prochain pas », cartes de cours à anneau, page de cours.
4. Couche commune injectée par `outils/construire.py` dans les ressources (barre de retour, polices, variables, thème partagé), sans toucher à leur logique ni à leurs clés.
5. Tests à chaque étape (contenu caché toujours caché, progression conservée, pas de défilement horizontal, vitesse), captures avant et après, mise à jour de `DESIGN.md`.
