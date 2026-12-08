# Test élève, Carnet vif (08.12.2026)

Joué par l'agent création web en suivant la fiche `eleve-testeur.md`, dans le panneau navigateur aux formats des profils, localStorage vide au départ (sauf T5). Pas de tests réels d'élèves disponibles (`rapports/tests-reels/` absent). Ce qui suit distingue l'observé du supposé.

## Cinq constats principaux

1. **Gênant. Première visite, « Ma classe » en bas renvoie à l'accueil.** Observé à 390 px : sans classe retenue, le bouton mène à `#accueil`, la page déjà affichée. Supposé : Noah le touche, rien ne change, c'est une impasse. Profils Noah, Aylin. **Corrigé dans la foulée** : sans classe retenue, le bouton fait défiler jusqu'à « Votre année » et place le focus sur la première classe (vérifié depuis `#afp`). Effort S. Capture `captures/2026-12-08_apres_premiere-visite_390_clair.jpg`.
2. **Gênant. « Jouer » n'apparaît qu'une fois la classe connue.** Observé : sans classe, le troisième bouton est « Au bureau ». Supposé : pour T6, Noah ne voit pas de « Jouer » avant d'avoir ouvert sa classe. Proposition, garder « Jouer » et mener au choix de classe. Effort S.
3. **Confort. Filières tronquées en haut sur téléphone.** Observé : la ligne d'onglets glisse, « Ressources », « Au bureau » et « Fiscalab » sont hors écran à 360 px, signalés par un fondu. Supposé : Inès ne les découvre pas, mais la recherche et la barre du bas couvrent ces cas. Effort S.
4. **Confort. Bouton « Thème » en double sur les révisions.** Observé : les 14 révisions ont leur propre bouton, la barre commune n'en ajoute donc pas ; les 47 autres pages ont le bouton de la barre. Rien à corriger, à garder en tête.
5. **Confort, défaut antérieur.** `planifier-un-petit-evenement` déborde de 13 px à 320 px (barre « Précédent, Suivant, Plein écran »). Effort S dans la page.

## Tâches

| Tâche | Aylin 360 | Noah 390 | Inès 360 | Luca 1366 | Sara clavier |
|---|---|---|---|---|---|
| T1 entraînement du jour | réussie, 2 actions (classe puis carte menthe) | réussie, 2 | réussie, 2 (« Préqualifiant (DC) » visible au premier écran) | réussie, 2 | réussie, recherche |
| T5 reprendre | réussie, 1 (grande carte menthe « Continuer ») | réussie, 1 | réussie, 1 | réussie, 1 | réussie |
| T6 mini-jeu | réussie, 2 avec classe retenue (« Jouer ») ; difficile sans | idem | idem | réussie, onglet filière | réussie |
| T8 faute de frappe | non joué | non joué | non joué | non joué | réussie (« elasticiter », « bilen » trouvent les bonnes révisions) |

T2, T3, T4 et T7 n'ont pas été rejoués en détail, la refonte ne change pas les pages de cours. Non testé : vrais appareils, lecteur d'écran, réseau lent réel.

---

## Deuxième passage : nouvelle page de cours (08.12.2026, soir)

Observé dans le navigateur, téléphone 390 px et ordinateur 1366 px, avec une progression partielle préparée (B4 : chapitres 16 et 17 faits, 18 à moitié ; A1 : chapitre 1 fait, un thème réussi dans la révision Démocratie).

| Tâche | Avant | Après |
|---|---|---|
| Savoir où j'en suis | barre « 5 sur 13 » et « Voir le détail » à ouvrir | carte « Votre prochain pas » : titre, chapitre, type, 1 toucher pour continuer |
| Trouver le chapitre en cours | défiler les 7 chapitres, tous ouverts | chapitres faits repliés, chapitre en cours cerclé « Vous en êtes ici », bandeau « Ch. 16 … Ch. 21 » collé en haut |
| Voir ce qui reste dans une révision à thèmes | ouvrir la révision | « 1 thème réussi sur 4 » et segments, sur la carte et sous la ressource |
| Rouvrir un chapitre fait | sans objet | 1 toucher sur l'en-tête ; un chapitre qu'on vient de finir reste ouvert |
| Distinguer cours, révision, exercice | pastille de type | inchangé (pastille avec icône), plus l'étiquette « Prochain » |

Points encore faibles
1. Le compte de la carte (« 5/13 ») et celui des révisions (« thèmes réussis ») mesurent deux choses différentes : la coche manuelle et le score réel. Une élève peut cocher une révision sans l'avoir réussie. Piste : expliquer en une ligne sous la carte, ou laisser tel quel et observer en classe.
2. Sur téléphone, la carte, les autres cours et le bandeau occupent le premier écran ; le premier chapitre arrive au deuxième écran. Piste : à mesurer avec de vrais élèves avant de compacter.
3. Les révisions espacées (« Révisions, … » du B4) n'ont pas encore de bilan réel sur la page de cours ; seules les 7 révisions à thèmes en ont un.

Non testé : vrais appareils, lecteur d'écran réel, élèves réels.
