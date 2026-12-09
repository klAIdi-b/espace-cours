# Contrôle avant publication, 09.12.2026 (lots A et B, étapes 9 et 10)

**FEU VERT pour la relecture de Le K.** Rien n'est publié. Il n'y a eu ni commit, ni push, ni artefact.

Les contrôles ont tourné sur une construction de test, puis la vraie construction a été lancée (`python outils/construire.py`, port 8080 libre).

| N° | Point | Résultat | Preuve |
|---|---|---|---|
| 1 | Données valides | Conforme | `site-data`, `espacees-data` (9 liens) et `manifest.webmanifest` sont du JSON valide. Les 63 pages sont les mêmes qu'avant, aucune n'est renommée. |
| 2 | Console | Conforme | Aucune erreur sur le portail et les 63 ressources, en clair et en sombre (Chrome sans interface, avec « réduire les animations »). |
| 3 | Mode édition | Non concerné | Le gabarit de l'artefact n'a pas été touché. `artefact/index.html` est identique au dépôt. |
| 4 | Contenu caché | Conforme | Les éléments cachés présents dans les données le sont exactement comme avant. Le message sur les corrections en vidéo ne révèle aucun chapitre. |
| 5 | Progression | Conforme | Aucune clé renommée. Deux progressions anciennes, relues à l'identique : `rev_B4_Ch20` (31 % acquis, valeur inchangée) et `revisions-espacees:v1`. Deux clés nouvelles : `espace-cours-visites-v1`, et la clé de session `espace-cours-visite`. |
| 6 | Requêtes externes | Conforme | Aucun domaine nouveau dans le portail, les ressources, `sw.js` et `hors-connexion.html`. Le service worker ne lit ni n'envoie aucune donnée d'élève. |
| 7 | Défilement horizontal | Conforme, une réserve | Largeurs 320, 360, 390, 768, 1024 et 1366, en clair et en sombre : aucun débordement. Réserve : « Planifier un petit évènement » déborde de 19 px seulement quand on rétrécit la fenêtre de 390 à 320 sans recharger. Ouverte directement à 320 px, la page ne déborde pas. |
| 8 | Thèmes et contrastes | Conforme | Trait de champ : 3,2:1 en clair, 3,7 à 4,6:1 en sombre. Tuiles du quiz : au moins 4,9:1 avec le texte blanc. Pastille « Hors connexion » : 5,4:1 en clair, 12:1 en sombre. |
| 9 | Tiret cadratin | Conforme | 0 dans les lignes ajoutées, dans les pages générées et dans DESIGN.md. |
| 10 | Parcours élève | Conforme | Chaque point des rapports du 09.12 a été rejoué : Associer à 320/360/390, Pour commencer, révisions espacées présélectionnées avec le retour au cours, recherche, Jouer en 3e CFC, quiz sans chrono, cycle au clavier. |
| 11 | Commentaires datés | Conforme | Étape 9 et étape 10 (09.12.2026) dans `src/portail.html`, `outils/couche_ressources.py`, `outils/construire.py` et `outils/application.py`. |
| 12 | Publication | À faire par la session principale | Relire l'artefact en ligne avec `comparer_artefact.py`. Il n'a pas changé ici. |

## Application installable

- Chrome ne signale aucune erreur d'installabilité (`Page.getInstallabilityErrors` est vide).
- Hors ligne, serveur arrêté :
  - une ressource déjà ouverte s'affiche ;
  - une ressource jamais ouverte mène à la page « Pas encore sur cet appareil » ;
  - le portail affiche le bandeau et la pastille.
- Mise à jour : après une nouvelle construction, la nouvelle version est servie dès la première ouverture avec réseau. Le bandeau « Nouvelle version » n'apparaît que sur une page restée ouverte pendant la mise à jour.
- Interrupteur d'arrêt (`"application": false`) : le service worker est désinscrit, les copies sont vidées, et il n'y a plus de manifeste.
