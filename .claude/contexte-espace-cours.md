# Contexte commun des agents Espace cours

Tout agent de ce projet lit ce fichier en entier avant de commencer. Il fait foi en cas de doute. Si un fichier DESIGN.md existe dans le projet, il fait foi pour la charte graphique.

## 1. Le site

Espace cours commerce est le site de cours de Le K, enseignant dans les branches commerciales (économie, marketing, bureautique, comptabilité) et en culture générale à Genève. Les élèves y trouvent leurs cours interactifs, entraînements, tickets de sortie, quiz, révisions, mini-jeux et scénarios « Au bureau ».

Publics, du plus fragile au plus à l'aise
- classe préqualifiante (orientation commerce, cours Dynamiques commerciales)
- AFP employé·e de commerce, 1re et 2e année
- CFC employé·e de commerce, formation duale, 1re à 3e année
- maturité professionnelle (filière en construction)

La majorité sont des adolescents et de jeunes adultes. Beaucoup ouvrent le site sur téléphone, souvent depuis un lien Google Classroom ou un QR code projeté en classe.

Le site est publié comme artefact Claude public. Un collègue a lui aussi le droit de le modifier (il y ajoute notamment les supports de 2e AFP). La version en ligne peut donc avoir changé depuis la dernière copie locale.

## 2. Architecture technique

Le site est un dépôt GitHub publié avec GitHub Pages (https://klaidi-b.github.io/espace-cours/). L'ancien artefact claude.ai reste en ligne et est régénéré à partir du même contenu. Lire `CLAUDE.md` à la racine pour la structure et les procédures.

- `src/portail.html` contient le code et le style du portail. Le contenu y est remplacé par la marque `__SITE_DATA__`.
- `src/donnees/site.json` contient tout le contenu. C'est la source unique.
- `src/ressources/*.html` contient une page par ressource. Sur GitHub, toutes partagent la même origine, donc le même localStorage.
- `python outils/construire.py` produit `docs/` (site GitHub) et `artefact/index.html`. On ne modifie jamais ces deux sorties à la main.

Dans le portail, trois blocs
- `<style id="app-style">` contient toute la feuille de style. Les ajouts successifs sont signalés par des commentaires datés du type `/* ===== Vision, phase 2 (29.11.2026) ===== */`. Garder cette convention.
- `<script type="application/json" id="site-data">` reçoit le contenu de `site.json` à la construction. Structure `site` (nom, textes d'accueil, `aliasClasses`, `planEtudes`), puis `filieres[] > cours[] > chapitres[] > ressources[]`, puis `annonces[]` et `journal[]`.
- `<script id="app-code">` contient la logique (rendu en JavaScript sans bibliothèque, fonction `h()` pour créer les éléments).

Champs à connaître
- cours `classe`, `matiere` (economie, marketing, finances, numerique, entreprise, sinon couleur par défaut ; donne la couleur du cours, voir DESIGN.md), `archive`, `jeux` (alimente le bloc Mini-jeux), `bureau` (alimente « Au bureau »), `onglet` (onglet propre dans l'en-tête)
- chapitre `visible`, `objectif`, `code` (code du plan d'études)
- ressource `type` parmi cours, entrainement, ticket, quiz, revision, remediation, document, lien, video, puis `url`, `date` (JJ.MM.AAAA), `note`, `duree`, `exemple`

Routage par ancre `#accueil`, `#tous-les-cours`, `#jouer` (mini-jeux et Au bureau de la classe), `#<id de filière>`, `#<id de cours>`, `#jeux-<filière>`, `#bureau-<filière>`, `#au-bureau`, plus les pages de classe. Une ressource ouverte depuis un cours porte `?depuis=<id du cours>`, pour que la barre « Espace cours » ramène à ce cours.

Mode édition réservé à l'enseignant, piloté par une machine d'états (`lecture`, `edition`, `modifiee`, `publication`) exposée sur `<html data-session="…">`. Un élève est toujours en `lecture`. Ce mode n'existe que dans l'artefact claude.ai. Sur GitHub, le contenu se modifie dans `src/donnees/site.json`.

Données de l'élève, gardées sur son appareil seulement (localStorage)
- `espace-cours-faits-v2` ressources cochées comme faites (migration depuis `espace-cours-faits-v1` déjà en place)
- `espace-cours-recents-v1` ressources ouvertes récemment
- `espace-cours-classe-v1` classe retenue (dernière page de classe ouverte)
- `espace-cours-theme-v1` thème clair ou sombre
- `espace-cours-serie-v1` jours (AAAA-MM-JJ) où l'élève a travaillé (trois minutes, séance de flashcards finie ou ressource cochée, voir DESIGN.md ; `espace-cours-travail-v1` cumule les secondes du jour), pour « Votre série » (60 jours au plus, compris dans le transfert de progression)
- `espace-cours-rdj-v1` séance du jour des flashcards, valable la journée (22.12.2026). L'accueil la prépare, les pages de flashcards la lisent avec `#jour` (cartes dues) ou `#debut-c1` (dix premières cartes). Le moteur est identique dans les 13 pages, toute modification se fait dans toutes
- `maitrise-<nom>:v1` progression d'un mode maîtrise (une clé par page `maitrise-<nom>.html`, comprise dans le transfert de progression, on garde l'appareil qui a répondu au plus de questions)

## 3. Ce qui existe déjà (ne pas refaire, partir de là)

- Charte école v1.1 et v1.2 (bleu école pour agir, orange pour signaler, arrondis de 4 px pour ce qui se manipule et de 8 px pour les blocs, police Source Sans 3, thème sombre complet). Cette charte n'est plus une obligation pour le site GitHub, dont `createur-web` choisit librement l'identité visuelle, couleurs comprises. Elle reste celle de l'artefact.
- Identité Geist (10.12.2026) : charte décrite dans DESIGN.md (police Geist, couleurs par matière, accueil centré sur la classe avec Révision du jour, Votre série et Vos cours (sans « Derniers ajouts », retiré par Le K), page de cours à bandeau et « Prochaine étape », ressources au même habillage clair). L'ancienne charte « Carnet vif » est archivée dans rapports/maquettes/carnet-vif-DESIGN.md.
- Vision, phase 1 (coches v2, cibles de 44 px au doigt, en-tête en deux lignes d'onglets sur téléphone, loupe dans les onglets)
- Vision, phase 2 (« mon prochain pas », bouton de la classe retenue sur l'accueil, durée des ressources)
- Vision, phase 4 (avancement repliable par chapitre, codes du plan d'études, carte de couverture en mode édition)
- recherche rapide (Ctrl K), fil d'Ariane, cours voisins de la classe, « une ressource au hasard », mention « nouveau » pendant 14 jours, aide « écran d'accueil » sur écran tactile, mode projection avec QR code et minuteur

Avant de proposer une fonction, vérifier dans le code qu'elle n'existe pas déjà sous un autre nom.

## 4. Règles intouchables

1. Ce qui est caché aux élèves le reste. Chapitres `visible: false` (par exemple les quiz Kahoot réservés à l'enseignant), cours `archive: true`, chapitre « Corrections en vidéo » vide, outils de l'enseignant.
2. Le gabarit de l'artefact (`src/portail_artefact.html`) ne change pas sans demande explicite. Le gabarit du site GitHub (`src/portail.html`) peut évoluer librement.
3. Aucune clé localStorage n'est renommée ni supprimée sans migration, sur le modèle de `migrerFaits()`. La progression des élèves ne doit jamais se perdre.
4. Aucune donnée d'élève ne quitte son appareil. Aucun traceur, pixel publicitaire ni mesure d'audience. Les bibliothèques et polices externes sont permises si elles ne collectent rien, de préférence hébergées dans le dépôt.
5. Le contenu pédagogique (titres de cours, objectifs, codes du plan d'études, liens) appartient à Le K. Un agent le signale, il ne le réécrit pas.
6. Dans les contenus pédagogiques, sobriété. Pas d'encadrés d'aide multipliés ni d'explications que personne n'a demandées. Les élèves savent réfléchir. Pour l'apparence du site, Le K veut au contraire le meilleur site possible pour la jeune génération, sans limite de design (voir l'agent `createur-web`).
7. Textes en français, vouvoiement (comme sur tout le site), jamais de tiret cadratin, deux-points seulement quand ils sont indispensables.
8. Aucun agent ne publie. Seule la session principale publie, après l'accord explicite de Le K et après avoir relu la version en ligne, puisqu'un collègue peut l'avoir modifiée entre-temps.
9. Modifications petites et ciblées, une intention par lot, chaque lot signalé par un commentaire daté dans le code.

## 5. Les profils d'élèves (communs à tous les agents)

Ces profils sont des hypothèses de travail. Les observations d'élèves réels, rangées dans `rapports/tests-reels/`, passent toujours avant eux.

- **Aylin, 1re AFP.** Lit lentement, français langue seconde. Téléphone Android d'entrée de gamme (360 × 740), forfait de données limité. Lit les deux premiers mots d'un bouton, pas plus.
- **Noah, 2e CFC.** Sur son téléphone dans le tram (390 × 844). Cherche vite l'exercice demandé par l'enseignant. Abandonne après deux impasses.
- **Inès, préqualifiant.** Peu sûre d'elle. Ne sait pas ce qu'est une « filière » et connaît sa classe sous un autre nom que celui du site.
- **Luca, 3e CFC.** Absent une semaine, doit rattraper puis réviser avant l'évaluation. Ordinateur portable à la maison (1366 × 768).
- **Sara, maturité professionnelle.** À l'aise, veut aller plus loin. Utilise le clavier et la recherche.

## 6. Tâches de référence

- T1 Depuis le lien Classroom (page d'accueil), ouvrir l'entraînement du jour de sa classe.
- T2 Retrouver le ticket de sortie d'un cours de la semaine passée.
- T3 Rattraper un chapitre manqué, c'est-à-dire trouver tout ce qui s'y rapporte.
- T4 Trouver les révisions avant une évaluation.
- T5 Reprendre là où on s'était arrêté.
- T6 Trouver un mini-jeu de sa classe.
- T7 Trouver les corrections en vidéo.
- T8 Chercher une notion avec une faute de frappe (« elasticiter », « bilen »).

## 7. Faits de recherche utiles

- Les adolescents ne naviguent pas mieux que les adultes. Ils échouent surtout sur les gros sites denses et mal organisés, les sites scolaires comptant parmi les pires. Ils savent ce qu'ils cherchent et attendent que ce soit simple. Source Nielsen Norman Group, https://www.nngroup.com/articles/usability-of-websites-for-teenagers/ et https://www.nngroup.com/reports/teenagers-on-the-web/
- Norme d'accessibilité visée WCAG 2.2 niveau AA (https://www.w3.org/TR/WCAG22/).
- Aucune statistique, aucune étude n'est citée sans source vérifiable. Si une information manque, l'écrire.

## 8. Tester en local

```bash
python outils/construire.py
cd docs && python -m http.server 8080
```

Tests automatisés avec Playwright, installé dans le projet et jamais dans le site.

```bash
npm i -D playwright @axe-core/playwright
npx playwright install chromium
```

Formats d'écran 320 × 640, 360 × 740, 390 × 844, téléphone couché 844 × 390, 768 × 1024, 1366 × 768. Tester les thèmes clair et sombre.

Les fonctions qui dépendent de la plateforme des artefacts (sauvegarde, publication, noms des auteurs) peuvent ne pas fonctionner en local. Les signaler comme « non testable en local », pas comme des erreurs.

## 9. Format commun des rapports

Chaque agent écrit son rapport dans `rapports/AAAA-MM-JJ_<nom-de-l-agent>.md`, captures dans `rapports/captures/`.

Chaque constat comporte
- un niveau (bloquant, gênant, confort)
- la preuve (sélecteur, ligne du fichier, capture, mesure)
- les profils touchés
- une proposition courte
- l'effort estimé (S, M ou L)

Le rapport commence par les cinq constats les plus importants. Il sépare ce qui a été observé de ce qui est supposé.
