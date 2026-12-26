# Mode maîtrise, ajouter un chapitre

Le mode maîtrise est un parcours qui mène l'élève jusqu'à la maîtrise d'un chapitre. Il commence par un diagnostic, montre une carte des compétences (niveaux de 0 à 5), propose des séances du jour avec des révisions qui reviennent sans prévenir, et se termine par une évaluation finale avec un cas pratique.

Il y a un seul moteur, `src/maitrise/moteur.html`, et un fichier de questions par chapitre, dans `src/maitrise/chapitres/`. Ajouter un chapitre revient à écrire ce fichier, puis à l'inscrire dans le site. On ne touche jamais au moteur pour cela.

## Les étapes

1. Écrire le fichier `src/maitrise/chapitres/<nom>.json`, par exemple `besoins-et-entreprise.json`. Le nom est en minuscules, sans accent, avec des tirets. **Une fois publié, il ne change plus**, car la progression des élèves est enregistrée sous ce nom.
2. Vérifier le fichier avec `python outils/maitrise.py --verifier`. Les erreurs bloquent, les avertissements sont à relire.
3. Générer la page avec `python outils/maitrise.py`. Elle apparaît dans `src/ressources/maitrise-<nom>.html`.
4. L'inscrire dans le cours, une seule fois.
   `python outils/ajouter_ressource.py --fichier src/ressources/maitrise-<nom>.html --nom maitrise-<nom> --cours <id du cours> --chapitre <id du chapitre> --titre "Mode maîtrise, <titre du chapitre>" --type revision --duree "10 min par séance"`
5. `python outils/construire.py`, vérifier en local, puis publier comme d'habitude.

Ensuite, toute modification du fichier JSON ou du moteur est reprise automatiquement par `construire.py`. On ne modifie jamais les pages `maitrise-*.html` à la main.

La progression se transfère d'un appareil à l'autre avec « Transférer ma progression », sans rien ajouter.

Les outils de démonstration (simuler le jour suivant, effacer la progression) apparaissent seulement en ajoutant `#enseignant` à la fin de l'adresse de la page.

## Le fichier d'un chapitre

```json
{
 "titre": "Gérer les changements",
 "classe": "1re AFP",
 "cours": "afp-a1",
 "chapitre": "c2",
 "config": { "cible": 3, "focus": 2, "parFocus": 3, "revisions": 2, "ok2": 2, "ok3": 3 },
 "competences": [ ... ],
 "questions": [ ... ],
 "cas_final": { ... }
}
```

`cours` et `chapitre` servent seulement de repère. Le lien affiché dans le site vient de l'étape 4.

### Les réglages (`config`)

Ils adaptent la longueur du parcours à la filière.

| Réglage | Rôle | AFP (conseillé) | CFC et maturité (conseillé) |
|---|---|---|---|
| `cible` | niveau à atteindre partout pour débloquer l'évaluation finale | 3 | 3 ou 4 |
| `focus` | compétences travaillées dans une séance | 2 | 2 |
| `parFocus` | questions par compétence travaillée | 3 | 3 ou 4 |
| `revisions` | questions de révision ajoutées à chaque séance | 2 | 2 ou 3 |
| `ok2` | bonnes réponses nécessaires pour le niveau 2 | 2 | 3 |
| `ok3` | bonnes réponses nécessaires pour le niveau 3 | 3 | 4 |

Le niveau 3 exige toujours d'avoir réussi lors de deux jours différents. Le niveau 4 exige trois jours, une question de transfert et une révision réussies. Le niveau 5 ne s'obtient jamais automatiquement, il se valide à l'oral.

### Une compétence

```json
{ "id": "pomoc", "nom": "Modèle POMOC", "cours": 1,
  "rappel": ["Phrase courte 1.", "Phrase courte 2.", "Phrase courte 3."] }
```

- `id` court, sans espace, unique dans le fichier.
- `cours` numéro du cours du dossier où la notion est vue (facultatif).
- `rappel` deux à quatre phrases, affichées quand l'élève se trompe deux fois de suite sur cette compétence.

Entre 4 et 10 compétences par chapitre.

### Carte des notions (facultatif, depuis le 26.12.2026)

Deux champs de plus dans une compétence transforment la liste en carte des notions. Sans eux, le chapitre fonctionne comme avant.

```json
{ "id": "bien", "nom": "Classer les biens", "pre": ["bes"],
  "rappel": ["…"],
  "lecon": {
    "objectif": "Classer un bien selon trois critères, en tenant compte de son usage.",
    "points": ["Point essentiel 1.", "Point essentiel 2.", "Point essentiel 3."],
    "exemple": { "situation": "Une situation concrète tirée du dossier.",
                 "etapes": ["Raisonnement, étape 1.", "Étape 2.", "Étape 3."] },
    "guide": { "id": "g-bien", "q": "…", "a": ["Bonne réponse", "…", "…"], "h": "Indice affiché d'office.", "e": "Explication." } } }
```

- `pre` les compétences à connaître avant celle-ci. Une notion s'ouvre quand chacun de ses prérequis atteint le niveau 2, ou a été réussi au diagnostic. Au moins une compétence est sans prérequis, et aucune boucle n'est permise. Éviter les liens qui sautent une rangée, la carte reste plus lisible.
- `lecon` affichée avant la première question d'une notion nouvelle, selon l'enseignement explicite. L'objectif et l'essentiel, puis un exemple commenté (je fais), puis la question guidée `guide` avec son indice (nous faisons), puis les questions de la séance (vous faites). La leçon n'apparaît pas si la notion a été réussie au diagnostic, mais reste consultable depuis la carte.
- Après deux erreurs de suite, le rappel renvoie aussi vers le prérequis le plus fragile, avec une question de base sur celui-ci.

### Une question à choix

```json
{ "id": "po2", "c": "pomoc", "k": "b",
  "q": "Le bureau s'équipe d'un nouveau logiciel. De quel type POMOC s'agit-il ?",
  "a": ["Outil", "Métier", "Organisation", "Produit"],
  "w": { "1": "Le type Métier concerne les compétences à apprendre, pas le logiciel lui-même." },
  "e": "Un logiciel est un outil de travail. C'est le type Outil.",
  "h": "Pensez à ce dont l'entreprise a besoin pour travailler." }
```

- `c` l'`id` de la compétence.
- `k` `"b"` pour une question de base, `"t"` pour une question de transfert (situation nouvelle, chasse à l'erreur, justification).
- `a` les réponses. **La première est toujours la bonne**, l'ordre est mélangé à l'écran. Les mauvaises réponses viennent des confusions fréquentes.
- `w` facultatif, une explication propre à une mauvaise réponse, repérée par sa position dans `a` (1 pour la deuxième réponse, 2 pour la troisième…).
- `e` l'explication, toujours affichée après la réponse.
- `h` facultatif, un indice.
- `d` mettre `"d": 1` sur **une** question par compétence, celle du diagnostic.

Viser 8 questions par compétence, dont au moins 3 de transfert.

### Une question de classement

```json
{ "id": "ie6", "c": "ie", "k": "t", "type": "m",
  "q": "Classez chaque situation.",
  "opts": ["Interne", "Externe"],
  "items": [["L'entreprise remplace son logiciel.", 0], ["Un concurrent s'installe.", 1]],
  "e": "Le logiciel est une décision de l'entreprise, le concurrent vient de l'environnement." }
```

Chaque élément de `items` donne le texte, puis la position de la bonne option dans `opts` (0 pour la première).

### Le cas final

```json
"cas_final": {
 "texte": "Situation fictive. Une courte situation qui mélange plusieurs notions du chapitre.",
 "questions": [ { "id": "fi1", "c": "pestel", "k": "t", "q": "…", "a": ["…", "…"], "e": "…" } ]
}
```

Trois à cinq questions, au même format. L'évaluation finale prend une question de transfert par compétence, puis les questions du cas. Elle est réussie à 75 %.

## Règles d'écriture

Vouvoiement, phrases courtes, une seule difficulté par question en AFP. Aucun tiret cadratin (bloqué par la vérification). Pas de deux-points dans les phrases (signalé). Aucun chiffre daté à mémoriser. Le dépôt est public, donc aucun document enseignant n'y va.
