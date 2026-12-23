---
name: verify
description: Vérifie qu'un changement d'Espace cours marche vraiment pour un élève, dans un navigateur au format téléphone (nombre de clics jusqu'à une révision, chaque cours et chaque ressource ouverts sans erreur, contenu caché toujours caché). À utiliser après tout changement de src/ ou d'outils/, avant de dire que c'est terminé et avant de publier.
argument-hint: "[ce qui a changé, facultatif]"
---

Vérifier : $ARGUMENTS

`/verify` sert pendant le travail. L'agent `controleur-publication` reste le dernier contrôle avant une publication importante.

1. **Dire ce qui doit être vrai** pour l'élève une fois le changement fait, en une phrase mesurable.
2. **Construire** : `python outils/construire.py`. Le bilan doit finir par « Tout est bon » ou « Rien ne bloque ».
3. **Suivre le parcours d'un élève** : `node .claude/skills/verify/parcours.mjs` (environ une minute). Pour une seule page, ajouter une partie de son nom, par exemple `revision-assurances`.
   Si Playwright manque : `npm i --no-save playwright && npx playwright install chromium`, une seule fois (`node_modules/` est ignoré par git).
4. **Comparer la mesure** des révisions en moins de trois clics avec le tableau de `PRODUCT.md`. Une baisse est un défaut. Une hausse voulue met le tableau à jour, avec la date.
5. **Faire l'exercice en entier** quand une ressource a changé : une réponse juste, une fausse, une vide, recommencer, recharger au milieu. Contrôler chaque bonne réponse contre le cours, car le script vérifie que la page marche, pas que son contenu est juste.
6. **Progression** : si une clé d'enregistrement ou le portail a changé, charger une progression créée avec la version précédente et vérifier qu'elle s'affiche intacte.
7. **Regarder** les écrans touchés à 360 et 1366 px, en clair et en sombre.
8. **Un défaut** : le corriger dans `src/`, puis reprendre au point 2. Ne jamais corriger `docs/` à la main, ni retirer un contrôle pour qu'il passe.

Compte rendu en français, sans jargon : ce qui a été vérifié et comment, la mesure, ce qui a été corrigé, ce qui n'a pas pu être vérifié. Ne pas publier. Attendre l'accord de Le K.
