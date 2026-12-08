# Page de cours et pages d'exercices, proposition « Carnet vif » (08.12.2026)

Étapes 1 à 3 de la méthode de création web : état des lieux, proposition, maquettes. Rien n'est implémenté. Constats joués avec les fiches architecte de navigation, élève testeur, mobile d'abord et accessibilité, dans le panneau navigateur (Playwright et axe ne sont pas installés : contrôles faits par scripts dans la page et à la main, à confirmer par un contrôle automatique).

## 1. État des lieux (observé)

Page de cours (`#cfc-b4`, `#afp-a1`)
- Sur téléphone 360 × 740, la première ressource arrive à 671 px, sous la barre du bas : aucun exercice visible sans défiler. Captures `2026-12-08_etat_cours-b4_360_clair.jpg`.
- Sur ordinateur 1366 × 768, l'en-tête du cours occupe environ 60 % du premier écran. À 1675 px, la colonne de contenu reste étroite avec un grand vide.
- « Où j'en suis » est éclaté en trois endroits : bouton « Continuer », ligne « Avancement » (détail replié), sommaire à droite qui ne montre ni ce qui est fait ni où l'on est.
- Sous 1180 px, le sommaire disparaît et rien ne le remplace (7 chapitres en B4, page de 3 800 px sur téléphone).
- Le bouton « Continuer » ne dit pas dans quel chapitre se trouve l'exercice.
- La coche « fait » est manuelle. Ce que l'élève a réellement réussi dans une révision (thèmes, scores) n'apparaît pas sur la page de cours.
- Type de ressource : petite pastille de texte seulement. Dans la plupart des cours, tout est « Révision » ; le vrai découpage (thèmes, exercices) est à l'intérieur de la ressource.

Page d'exercice (révision Démocratie et médias)
- Ancienne identité : titre bleu #1F4E78, filet et « THÈME 1 » orange #E8601C, boutons bleus. L'orange du « THÈME 1 » a un contraste de 3,4:1 en 12 px, sous le seuil de 4,5:1 (WCAG 1.4.3).
- `lang` absent sur cette page et sur 22 autres ressources (23 sur 63, WCAG 3.1.1). La version publiée n'ajoute `lang` qu'au portail.
- Dans une série, l'en-tête complet (école, titre, sous-titre, filet) reste en haut et pousse la question vers le bas ; « Retour aux thèmes » est un petit lien texte ; la barre de progression est un filet fin sans nombre de bonnes réponses ; « Valider » est en bas, hors de l'écran dès que la question a 6 éléments.
- Quatre boutons « Commencer » identiques sur l'écran des thèmes : un lecteur d'écran ne sait pas lequel est lequel (WCAG 2.4.6).
- Une série interrompue n'est pas mémorisée : seul le meilleur score par thème est gardé (`ca4a-revision-v1`).

## 2. Ce que montrent les maquettes

`maquette-page-cours.html` (cours réels au choix, situation simulée : rien de fait, à mi-parcours, tout fait)
- Une seule carte « Votre prochain pas » en tête : anneau « 5/13 », titre de l'exercice, « Chapitre 3 sur 7 · titre · type », bouton « Continuer ». Sur téléphone, le bouton est visible au premier écran.
- Chaque chapitre a un état visible (rond vide, à moitié plein, menthe cerclé avec trait), un compte « 1 sur 2 » et l'étiquette « Vous en êtes ici ». Les chapitres finis se replient.
- Types distingués par un libellé et une icône (Cours, Exercice, Révision, Quiz, Ticket de sortie, Remédiation), jamais par la couleur seule.
- Proposition : pour les révisions dont on connaît le moteur, l'avancement réel lu dans la ressource (« 2 thèmes réussis sur 4 »), en plus de la coche.
- Ordinateur : colonne de droite collante « Dans ce cours » avec l'état de chaque chapitre et le chapitre en cours souligné pendant le défilement, puis « Autres cours de la classe ».
- Téléphone : bandeau collant « Ch. 1 … Ch. 7 » avec l'état de chaque chapitre, qui suit la lecture.

`maquette-exercice.html` (contenu réel des 4 thèmes et 44 exercices, tous les types d'exercice)
- Accueil : « 1 thème réussi sur 4 », une barre par thème, un bouton « Continuer avec le thème 2, Le fédéralisme ». Tuiles avec état en texte et icône, boutons « Commencer », « Reprendre » ou « Refaire » nommés pour le lecteur d'écran.
- Dans un thème : repère collant avec « ← Thèmes » (44 px), « Thème 2 sur 4 · titre », étapes Rappel, Exercices, Résultat, une piste par question (juste en menthe, à revoir hachurée rouge, en cours en encre) et « 2 justes, 1 à revoir ».
- Bouton « Valider » puis « Question suivante » dans une barre au pouce sur téléphone.
- Correction : menthe cerclée « Bonne réponse » ou rouge « À revoir » avec icône, explication annoncée au lecteur d'écran.
- Résultat : score, questions à revoir, « Refaire mes erreurs », « Thème suivant », envoi du résultat (simulé, rien n'est envoyé).
- Vérifié : aucune erreur console, pas de défilement horizontal à 320, 360, 390 et 1366 px, clair et sombre, animations coupées si l'élève les réduit.

## 3. Constats des conseillers et désaccords

- Architecte de navigation : un seul « prochain pas » par page, le même nom partout (« Continuer »), le chapitre toujours nommé. D'accord avec la maquette.
- Élève testeur : Noah et Aylin trouvent l'exercice suivant en une action dans la maquette, contre un défilement puis un choix dans l'actuel (supposé, à vérifier avec de vrais élèves).
- Accessibilité : contraste de l'orange, `lang` manquant, boutons homonymes, couleur seule pour les états. Tous corrigés dans les maquettes.
- Désaccord 1, accès aux chapitres sur téléphone. L'architecte veut le bandeau collant (on voit toujours où l'on est). Mobile d'abord préfère un bouton « Chapitres » qui ouvre une liste, pour garder 56 px d'écran. Recommandation : le bandeau, car l'écran gagné par la nouvelle carte « prochain pas » compense, et il n'apparaît que sur les pages de cours.
- Désaccord 2, repli des chapitres finis. L'architecte craint qu'un élève ne retrouve plus un exercice fait (« un objet reste au même endroit »). Accessibilité et mobile y gagnent en longueur de page. Recommandation : replier, le titre et le compte restent visibles et un toucher rouvre.

## 4. Stratégie pour les 63 ressources

Familles de gabarits trouvées (même jeu de variables de couleur)

| Famille | Pages | Exemples |
|---|---|---|
| Scénarios « Au bureau » | 24 | le-telephone-sonne, la-facture-en-double |
| Révisions compactes (bouton Thème) | 13 | revisions-contexte-economique, revision-generale-b4-economie |
| Révisions et entraînements à thèmes | 11 | revisions-democratie-et-medias, ticket-de-sortie-environnement-proche |
| Ateliers | 3 | atelier-flux-cg5 |
| Mini-jeux | 3 | mini-jeux-afp |
| Pages uniques | 9 | fiscalab, quiz-cg1-a-cg3, histoire-economique, revisions-espacees… |

5 familles couvrent 54 pages sur 63.

Recommandation, en deux temps
1. Couche commune par famille à la construction (dans `outils/construire.py`, sans toucher `src/ressources/`) : redéfinir les variables de couleur de chaque famille en clair et en sombre avec celles du carnet, titres en Bricolage, rayons et boutons pilules, `lang="fr"` ajouté. La logique et les clés d'enregistrement restent intactes, et l'on peut revenir en arrière famille par famille. Effort M.
2. Repérage dans les moteurs, page par page mais un moteur à la fois : repère collant, pistes par question, bouton au pouce, boutons nommés. Commencer par la famille à thèmes (11 pages, même moteur que la maquette), puis les révisions compactes. Effort M par famille. Les clés existantes restent ; une reprise de série en cours demanderait une clé nouvelle, préfixée par le nom de la page.

Risques
- Couleurs codées en dur hors variables (environ 20 à 30 par page, et l'orange du bouton d'envoi du résultat écrit dans le script) : à remplacer par une règle de plus forte priorité, à vérifier page par page.
- Juste et faux doivent rester distincts en sombre comme en clair : contrôle de contraste automatique par famille avant publication.
- Les 9 pages uniques (Fiscalab notamment) gardent la couche actuelle, à reprendre seulement si Le K le demande.
- La reprise page par page de 63 fichiers, sans couche commune, serait plus longue (L) et plus risquée pour la progression des élèves.
