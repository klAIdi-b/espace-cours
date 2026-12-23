# Espace cours, modèle de menace

Ce que nous protégeons, contre quoi, et ce que nous acceptons.

## Ce qui a de la valeur

1. La vie privée des élèves, dont beaucoup sont mineurs.
2. Leur progression, enregistrée sur leur appareil seulement.
3. Ce qui est réservé à l'enseignant (chapitres cachés, corrigés, quiz Kahoot).
4. Les liens déjà postés dans Google Classroom.

## Règles fermes

- Aucune donnée d'élève ne quitte son appareil. Aucun compte, aucun nom demandé, aucun traceur, aucune mesure d'audience.
- Une page ne contacte aucun autre site à l'ouverture. Polices et scripts sont dans le dépôt.
- Le dépôt est public. Un corrigé, une version enseignant ou un nom d'élève n'y entre jamais, même dans un brouillon ou un commentaire, car l'historique garde tout.
- Cacher un chapitre dans `site.json` ne suffit pas à le rendre secret, puisque ce fichier est lui aussi public. Un contenu vraiment confidentiel reste hors du dépôt.
- Une clé d'enregistrement ou une adresse de page publiée ne se renomme jamais sans migration.

## Risques connus et acceptés

- **Les bonnes réponses des exercices sont lisibles dans le code des pages.** Le site sert à s'entraîner, jamais à évaluer. Ne pas compliquer les pages pour les masquer. Une évaluation notée passe par un autre outil ou par le papier.
- **Une progression peut être falsifiée ou effacée par l'élève.** Elle ne compte dans aucune note.
- **Toutes les pages partagent le même stockage** (même adresse sur GitHub, sites voisins compris). D'où une clé propre à chaque page, préfixée par son nom.

## Quand demander à Le K

Avant tout service en ligne, tout formulaire, toute statistique de visite, toute page qui demanderait un nom ou une adresse, et avant de rendre visible un contenu caché.
