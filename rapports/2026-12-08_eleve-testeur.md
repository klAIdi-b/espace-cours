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
