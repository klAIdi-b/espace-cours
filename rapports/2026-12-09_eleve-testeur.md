# Test élève, site en ligne après la refonte Carnet vif (09.12.2026)

Joué par l'agent eleve-testeur sur https://klaidi-b.github.io/espace-cours/ dans le navigateur intégré, aux formats 360 × 740, 390 × 844 et 1366 × 768, en clair et en sombre. Départ depuis l'accueil avec un localStorage vide, sauf pour T5 (progression préparée en cochant cinq ressources de B4). Pas de tests réels d'élèves (`rapports/tests-reels/` absent).

Limite de méthode, observée. Un autre agent pilotait en même temps le même navigateur (premier onglet) et écrivait dans le même localStorage (thème, `od-tab`, `revisions-espacees:v1`). J'ai continué dans un onglet à part, mais le thème et la classe retenue ont parfois été changés sous mes yeux. Les constats ci-dessous ont tous été revérifiés dans mon onglet. Pas de captures enregistrées dans `rapports/captures/` (consigne de ne rien écrire d'autre que ce rapport), les preuves sont des mesures et des sélecteurs.

## Cinq constats principaux, par gravité

1. **Gênant, presque bloquant. Les questions « Associer » sont coupées à droite sur téléphone dans 11 ressources.** Observé à 360 et 390 px dans `revisions-democratie-et-medias.html`, question 1 du thème 1. Le titre de la question (« Associez chaque droit politique à sa d… »), les listes et la correction sont coupés. Mesure, `.stage-body` fait 326 px, son contenu 450 px, car la grille s'élargit à la taille de l'option la plus longue de la liste, `.stage` a `overflow:hidden`, donc on ne peut pas faire défiler. Même règle CSS (sans `min-width:0`) dans les révisions Démocratie, Gérer les changements, Fonctions et organisation, Assurances, Droit d'auteur, Évaluation 2, la remédiation, les deux entraînements et les deux tickets de sortie préqualifiant, et Fonctions Excel E3 (les trois ateliers ont déjà la correction). Profils Aylin, Noah, Inès. Proposition, ajouter `grid-template-columns:minmax(0,1fr)` à `.stage-body` et `max-width:100%` aux listes dans ces pages. Effort S.
2. **Gênant. La carte « Pour commencer » propose la plus ancienne ressource, pas celle du jour.** Observé à 390 px sur `#cfc-dco-e12` : la grande carte propose « Révision données et sécurité » (27.09) alors que la ressource marquée « Nouveau » est « Révisions Droit d'auteur » (25.11), deux écrans plus bas. Même chose sur `#afp-d1` (propose le cours du 23.10, pas l'atelier du 06.11) et sur l'accueil avec une classe retenue (« Commencer : Biens, rareté et prix », 01.10). Supposé, Noah touche la grande carte et ouvre le mauvais exercice (T1 échouée). Profils Noah, Aylin, Inès. Proposition, quand rien n'est coché, proposer la ressource la plus récente (ou celle marquée « Nouveau ») plutôt que la première du cours. Effort S.
3. **Gênant. Les « Révisions espacées, chapitre 16 … 21 » mènent toutes à la même page, qui ne sait pas d'où l'on vient.** Observé, les six liens de B4 (et ceux de DCO E1-E2, Comptabilité) pointent vers `ressources/revisions-espacees.html` sans paramètre. La page s'ouvre sur « Votre année » et la liste de tous les chapitres, sans le chapitre 18 présélectionné. La carte « Votre prochain pas » dit « Continuer : Révisions espacées, chapitre 18 » et mène à cet écran générique. En plus, le retour « ← Espace cours » de cette page mène toujours à `#cfc-dco-e12` (2e CFC), même quand on vient de B4 (3e CFC), et la liste « Votre année » n'a pas de « 1re CFC » alors que la Comptabilité de 1re CFC y renvoie. Profils Luca, Noah. Proposition, passer le chapitre et le cours dans l'adresse (`?chapitre=b4-18&depuis=cfc-b4`) et s'en servir pour la présélection et le retour. Effort M.
4. **Gênant. « Corrections en vidéo » (T7) introuvable, et la recherche répond à côté.** Observé, aucun chapitre de corrections n'est visible (ils sont vides, donc cachés, c'est conforme). Mais rien ne le dit à l'élève. La recherche « correction » propose « Révisions Évaluation 2 » et « Remédiation », « vidéo » propose « Révisions, modérateur de feed », « examen » ne donne rien. Profils tous. Proposition, quand la recherche contient « correction » ou « vidéo », afficher une ligne « Pas encore de corrections en vidéo, demandez à votre enseignant », ajouter « examen, évaluation, test » comme synonymes de révision. Effort S.
5. **Gênant pour Aylin. En rouge, la correction commence par « Bonne réponse ».** Observé dans les révisions à thèmes : une réponse fausse affiche une pastille rouge hachurée et le texte « Bonne réponse, Demander une votation… ». Supposé, Aylin lit les deux premiers mots et croit avoir juste. Proposition, écrire « Faux. Réponse attendue : … » (ou « À revoir. La bonne réponse est … »). Effort S. Le contenu appartient à Le K, à valider avec lui.

Autres constats, confort
- « Jouer » sans classe retenue (360 px) : la page ne bouge pas (on est déjà en haut), le focus va sur « 1re AFP » sans contour visible, « Accueil » reste en surbrillance. Aucun message « Choisissez d'abord votre classe ». Impasse probable pour Noah. Effort S.
- 3e CFC n'a aucun mini-jeu. « Jouer » mène à « CFC, Mini-jeux », qui ne contient que des jeux de 2e CFC (DCO), sans le dire. Effort S (une phrase).
- Bandeau collant de B4 : la révision générale s'affiche « Ch. 7 » au lieu de « Révision » ou « Générale ». En-têtes mélangés « Partie 1 sur 7 » et « Chapitre 7 sur 7 ». Effort S.
- Une ressource cochée « fait » peut afficher « 0 question acquise sur 40 » juste en dessous (la coche et le score réel se contredisent). Déjà signalé le 08.12.
- La recherche « jouer » propose Comptabilité et « Premier jour à l'accueil » (rapprochement avec « jour »), « bilen » ajoute « Le tri des entreprises » en second. La tolérance aux fautes est un peu large.
- Les résultats de recherche n'ont pas de date, alors que T2 parle de « la semaine passée ».
- Sur `#cfc-dco-e12` à 390 px, la ligne « Autres cours » montre un seul bouton tronqué, « Excel (DCO E3) » est caché hors écran.
- `revisions-democratie-et-medias.html` affiche « DCO A » en surtitre alors que le site parle de « A1 ». Inès et Aylin peuvent douter d'être au bon endroit.
- Une réponse donnée dans un thème n'est pas gardée si l'on quitte avant la fin (le thème redevient « Pas encore commencé »). Observé une fois, à confirmer.
- L'accueil affiche « 45 ressources en ligne », la mission parle de 63 pages (les mini-jeux et « Au bureau » ne sont sans doute pas comptés). À vérifier.

Ce qui marche bien (observé)
- Premier écran à 360 px, titre, « Votre année » avec les six classes, recherche. « Préqualifiant (DC) » visible sans défiler.
- T5, une seule touche, grande carte « Continuer » sur l'accueil et sur le cours, chapitres faits repliés, bandeau des chapitres collé en haut, cercles fait, à moitié, à faire lisibles en clair et en sombre.
- Clavier, lien « Aller au contenu », Ctrl K, flèches dans les résultats, Échap. Le thème choisi sur le portail est bien repris dans les ressources.
- Ce qui est caché le reste, aucun Kahoot ni chapitre vide visible, la recherche « kahoot » ne donne rien.
- La filière Maturité vide propose « En attendant » trois cours utiles.

## Tableau tâches × profils

Nombre d'actions entre parenthèses (touchers ou clics, sans compter le défilement). « Sans objet » quand la ressource n'existe pas pour la classe du profil.

| Tâche | Aylin 1re AFP, 360 | Noah 2e CFC, 390 | Inès préqualifiant, 360 | Luca 3e CFC, 1366 | Sara maturité, clavier |
|---|---|---|---|---|---|
| T1 entraînement du jour | difficile (3 : classe, cours D1, ressource), la carte propose le cours du 23.10, pas le plus récent | échouée si elle suit la grande carte (ouvre la révision du 27.09), réussie en 4 si elle défile jusqu'à « Nouveau » | réussie (3 : classe, cours CG3, carte) si l'enseignant nomme le thème, difficile sinon, la page de classe ne montre rien de daté | réussie (3) | réussie (recherche, 3) |
| T2 ticket de la semaine passée | sans objet (aucun ticket en AFP) | sans objet | difficile (3 à 5) : deux tickets, dates visibles seulement dans les cours, recherche sans date | sans objet | réussie par la recherche « ticket » (2), sans date |
| T3 rattraper un chapitre | réussie (3), tout est groupé par chapitre | réussie (3) | réussie (3) | difficile : tout est regroupé, mais rien n'indique quel chapitre a été vu quelle semaine (toutes les révisions datées du 17.11) | réussie |
| T4 révisions avant l'évaluation | réussie (3), révisions dans A1 | réussie (3) | réussie (3), cours « Révisions et évaluations » | réussie (3), « Révision générale » dans le sommaire de droite | difficile : « examen » ne trouve rien, « révision évaluation » ne donne que du préqualifiant |
| T5 reprendre | réussie (1) | réussie (1), mais la carte « Révisions espacées, chapitre 18 » ouvre une page générique | réussie (1) | réussie (1) | réussie (1) |
| T6 mini-jeu de sa classe | réussie (2) avec classe retenue, difficile sans (« Jouer » ne réagit pas) | réussie (2) | réussie (2, puce « Mini-jeux » de la classe) | échouée : aucun jeu de 3e CFC, « Jouer » montre ceux de 2e CFC sans le dire | sans objet (maturité vide), trouve tous les jeux par « jeu » |
| T7 corrections en vidéo | échouée | échouée | échouée | échouée | échouée (la recherche propose des révisions) |
| T8 faute de frappe | réussie (« Chercher » en bas, 2) | réussie | réussie | réussie | réussie (« elasticiter » donne les deux révisions du ch. 17, « bilen » donne « Révisions espacées, le bilan » en premier) |

Rappel des seuils de la fiche, réussie sans aide en deux hésitations au plus, difficile avec plus d'hésitations ou un retour en arrière, échouée en cas d'abandon ou de mauvaise ressource.

## Observé ou supposé

Observé dans le navigateur, toutes les adresses, textes, mesures de largeur, liens et comportements cités. Supposé, les réactions des profils (Aylin croit avoir juste, Noah touche la grande carte, Luca ne sait pas quel chapitre il a manqué).

## Non testé

- Vrais téléphones (Android d'entrée de gamme, iPhone), clavier virtuel ouvert, réseau lent réel.
- Lecteur d'écran réel (seuls les libellés `aria-label` ont été lus).
- Les 63 ressources une par une, seules la révision Démocratie et médias, la page Révisions espacées et la recherche du code CSS ont été vérifiées, le défaut n° 1 est déduit du code pour les 10 autres pages.
- Format couché 844 × 390, tablette 768 × 1024, 320 px.
- Le parcours depuis un vrai lien Google Classroom ou un QR code.
- Un test propre du thème par défaut (préférence système), faussé par l'autre agent qui écrivait le thème au même moment.
