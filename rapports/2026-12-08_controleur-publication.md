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

---

## Deuxième passage : page de cours et couche des ressources (08.12.2026, soir)

**FEU VERT**, sous réserve de l'accord de Le K. Rien n'est publié.

| Point | Résultat | Preuve |
|---|---|---|
| 1 Données | conforme | `site.json` non modifié, `site-data` identique, nouveau bloc `avancement-data` en JSON valide (7 révisions décrites) |
| 2 Console | conforme | aucune erreur sur l'accueil, les 4 filières et les 24 cours (clair et sombre), ni sur les 63 ressources chargées avec un capteur d'erreurs |
| 3 Mode édition | conforme | `SESSION` et outils d'édition inchangés ; en édition, l'ancienne page de cours est conservée (branche `etat.edition`) |
| 4 Contenu caché | conforme | aucune mention de Kahoot ni de « Corrections en vidéo » dans le DOM des 24 cours ; `cfc-r3` affiche seulement le message d'archive ; bandeau et sommaire ne listent que les chapitres publics |
| 5 Progression | conforme | `espace-cours-faits-v2` lu et écrit au même format ; les clés des révisions (`ca4a-revision-v1`, `a1-changements-revision-v1`, etc.) sont seulement lues ; aucun `setItem` ajouté ; `src/ressources/` intact (git) |
| 6 Réseau | conforme | toutes les requêtes vont vers le site lui-même (pages et polices locales) |
| 7 Défilement horizontal | conforme | 0 page en défaut, de 320 à 1366 px, clair et sombre, portail et 63 ressources ; la page « Planifier un petit événement » qui dépassait à 320 px est corrigée |
| 8 Thèmes | conforme | familles vérifiées par calcul : texte 15 à 18:1, texte doux 5,7 à 7,8:1, juste 5,6:1 et faux 5,6:1 sur leurs fonds en clair (10,1 et 7,4:1 en sombre) ; couleurs prises dans la charte |
| 9 Tiret cadratin | conforme | aucun dans les ajouts |
| 10 Tests rejoués | partiel | pas de dossier `outils/tests/` ; parcours rejoués à la main (voir rapport élève) |
| 11 Commentaires datés | conforme | « Carnet vif, étape 7 » dans le portail, « étape 6 » dans la couche des ressources |
| 12 Publication | rappel | relire la version en ligne et le `journal` avant de publier |

Artefact : `artefact/index.html` identique octet pour octet, `src/portail_artefact.html` intact.

À surveiller : juste et faux se distinguent par la teinte (vert, rouge) et par les mots des pages (« À revoir », « Juste ») ; leur luminosité est proche en clair. Non testable en local : vrais appareils, lecteur d'écran réel, réglage « réduire les animations » basculé dans le système (règles présentes et vérifiées).

## Phase 6, Carnet vif étape 8 (08.12.2026)

**BLOQUÉ** pour une seule raison, extérieure au code : le dossier `docs/` du dépôt est vide. `construire.py` a échoué sur `shutil.rmtree(docs)` (WinError 32) parce qu'un serveur local `python -m http.server 8080` lancé dans `docs/` tient le dossier ouvert. Rien n'a été forcé. Pour lever le blocage, arrêter ce serveur puis lancer `python outils/construire.py`. Tous les contrôles ci-dessous ont été faits sur une construction identique dans un dossier de travail (sources et outils identiques au dépôt).

1. Données : `site.json` non modifié. Conforme.
2. Console : aucune erreur sur le portail (accueil, filières, cours, classes, `#au-bureau`, `#jeux-`, `#bureau-`) ni sur les 63 ressources, clair et sombre. Conforme.
3. Mode édition : absent de GitHub, `src/portail_artefact.html` non touché, `artefact/index.html` identique octet pour octet. Conforme.
4. Contenu caché : aucun quiz Kahoot, aucun chapitre « Corrections en vidéo », aucun cours archivé dans les pages rendues, aux 6 largeurs, clair et sombre. Conforme.
5. Progression : aucune page de `src/ressources/` modifiée, aucune clé renommée. Lecture seule vérifiée : `rev_B4_Ch16` et `ca4a-revision-v1` identiques avant et après affichage du cours et une série jouée en cours (format `{best,total,last}` inchangé). Conforme.
6. Réseau : aucune requête nouvelle (icônes en SVG intégré). Conforme.
7. Défilement horizontal : aucun, portail et 63 ressources, à 320, 360, 390, 768, 844 et 1366 px, clair et sombre. Conforme.
8. Thèmes et contrastes : texte visible des 7 pages uniques sans paire sous AA (balayage calculé, clair et sombre). Paires nouvelles : encre sur menthe 14,6, croix blanche sur rouge 6,5, rouge sur rouge pâle 5,6 (clair) et 7,4 (sombre), gris doux 6,2 à 7,8, hachures rouge clair sur fond sombre au-dessus de 3. Fiscalab reste en clair (pas de thème sombre dans la page). Conforme.
9. Tiret cadratin : aucun dans les fichiers modifiés. Conforme.
10. Tests élève : non rejoués en entier, noté non testé.
11. Commentaires datés « Carnet vif, étape 8 (08.12.2026) » présents. Conforme.
12. Avant de publier, relire l'artefact en ligne avec `comparer_artefact.py`.
