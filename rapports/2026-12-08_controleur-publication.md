# Contrôle avant publication, Carnet vif (08.12.2026)

Joué par l'agent création web en suivant la fiche `controleur-publication.md`, dans le panneau navigateur, serveur local `python -m http.server --protocol HTTP/1.1`. Playwright n'est pas installé dans le projet, les contrôles ont été faits par scripts dans la page.

**FEU VERT technique**, sous réserve des points « à décider » plus bas et de la validation visuelle de Le K. Rien n'a été publié.

| Point | Résultat | Preuve |
|---|---|---|
| 1 Données | Conforme | `construire.py` vérifie les identifiants et les pages, 63 ressources construites, artefact identique octet pour octet à l'avant |
| 2 Console | Conforme | aucune erreur sur accueil, 5 filières, cours, classes, `#au-bureau`, `#jeux-*`, `#bureau-*`, et sur les 63 ressources chargées une à une |
| 3 Mode édition | Conforme | tableau `SESSION` inchangé (comparaison avec la sauvegarde) ; la barre du bas n'apparaît pas en édition |
| 4 Contenu caché | Conforme | recherche « Kahoot », « enseignant », « Renforcement », « Habitat », « Foodhall », « Swiss Pop », « Corrections en vidéo » : aucun résultat ; aucune de ces mentions dans les pages de filière, de cours et de classe. `#cfc-r3` en accès direct affiche comme avant « Ce cours est archivé », sans ses chapitres |
| 5 Clés localStorage | Conforme | progression v1 et v2, classe retenue et récents chargés avec l'ancien format : 2 coches affichées, v1 migrée puis supprimée comme avant ; `rev_theme` seul repris en `espace-cours-theme-v1` |
| 6 Requêtes externes | Conforme, en mieux | avant 3 requêtes Google Fonts sur le portail, après 0 ; plus aucune sur les ressources (quiz CG1 à CG3 et révisions espacées compris) |
| 7 Défilement horizontal | Conforme pour le portail | 320, 360, 390, 768, 844 couché, 1366, clair et sombre. Ressources : une seule déborde, `planifier-un-petit-evenement` à 320 px (333 px), défaut antérieur (le même débordement existe avec la police d'origine) |
| 8 Thèmes | Conforme | toutes les couleurs ajoutées passent par des variables, sauf l'encre #16151C posée sur les couleurs vives, voulue par la charte |
| 9 Tiret cadratin | Conforme | 0 dans `docs/index.html`, `site.json` et les ajouts |
| 10 Tests rejoués | Non testable | pas de dossier `outils/tests/` ni de rapport `eleve-testeur` antérieur |
| 11 Commentaires datés | Conforme | « Carnet vif, étape 1/2 (08.12.2026) » dans le portail, « étape 5 » dans `construire.py` |
| 12 Publication | Rappel | relire la version en ligne et le `journal` avant de publier |

Non testable en local, `prefers-reduced-motion` émulé (règles présentes et vérifiées dans la feuille de style, pas de bascule réelle du réglage) et fonctions propres à l'artefact.

Reste dans le code une chaîne vers Google Fonts dans `construireDocument` du portail, utilisée seulement par l'ancien mode édition de l'artefact, inactif sur GitHub.
