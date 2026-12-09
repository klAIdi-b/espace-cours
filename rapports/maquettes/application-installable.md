# Application installable, proposition technique (08.12.2026)

Proposition seulement. Rien n'est encore modifié dans `src/`, `outils/`, `docs/` ni `artefact/`. Maquette à ouvrir sur le téléphone : `rapports/maquettes/maquette-installation.html`.

## En deux phrases

Le site reçoit une petite fiche d'identité (le « manifeste », avec le nom, les couleurs et l'icône du carnet) et un petit programme de fond (le « service worker »). Celui-ci garde sur le téléphone une copie du portail et de chaque ressource déjà ouverte. Quand il y a du réseau, l'élève reçoit toujours la version en ligne. La copie ne sert que s'il n'y a pas de réseau.

## 1. État des lieux (version en ligne, commit e278690)

- Il existe déjà une aide « Ajouter Espace cours à l'écran d'accueil » sur l'accueil, sur écran tactile seulement (`aideEcranAccueil`, clé `espace-cours-ecran-accueil-masque-v1`). Elle crée un simple raccourci et dit qu'une connexion reste nécessaire.
- Aucun manifeste, aucun service worker. Le site ne peut pas s'installer proprement : sur Android, « Ajouter à l'écran d'accueil » crée un simple raccourci vers le navigateur. Hors connexion, rien ne s'affiche.
- Ce qui est publié pèse :
  - le portail `index.html`, environ 300 Ko (75 Ko compressé sur le réseau) ;
  - trois polices, 115 Ko ;
  - 63 ressources, 5 Mo en tout (1,5 Mo compressé). La médiane est de 60 Ko, Fiscalab est la plus lourde avec 370 Ko.
- Les seules adresses externes sont les liens vers claude.ai et Kahoot, ainsi que deux bibliothèques (QR code, lecteur PDF) chargées seulement par des fonctions d'enseignant. Les polices sont déjà dans le dépôt, donc tout ce dont un élève a besoin vient de la même adresse.
- Point faible actuel sur iPhone : Safari peut effacer les données d'un site qui n'a pas été ouvert depuis 7 jours d'utilisation de Safari. La progression `localStorage` en fait partie. Une application installée sur l'écran d'accueil n'est pas soumise à cet effacement. C'est un gain réel pour les élèves.

## 2. Références retenues

Je n'ai pas fait de recherche en ligne pour cette fiche. Les pratiques ci-dessous viennent des applications web connues et des recommandations publiées des navigateurs.
- Les applications web d'apprentissage et de musique les mieux faites demandent l'installation tard, après un usage réel, et jamais par une fenêtre qui bloque l'écran.
- La règle « réseau d'abord » pour les pages est la plus sûre pour un site qui change souvent. La copie ne sert qu'en secours.
- Un petit bandeau calme signale le hors connexion, sans écran d'erreur rouge.
- On ne supprime jamais le fichier du service worker. Pour le retirer, on publie une version qui se désinstalle elle-même.

## 3. Ce qui est ajouté au site GitHub

Tout est produit par `python outils/construire.py`. Le K n'a aucune étape en plus, ni aucun outil à installer (Pillow, déjà présent, dessine les icônes).

| Fichier publié | Rôle |
|---|---|
| `docs/manifest.webmanifest` | Nom « Espace cours », nom court « Espace cours », couleurs, icônes, `start_url` et `scope` à `/espace-cours/`, `display: standalone` |
| `docs/sw.js` | Le service worker. Il contient le numéro de version de la construction. |
| `docs/hors-connexion.html` | Petite page affichée si l'élève ouvre une ressource jamais ouverte, sans réseau |
| `docs/icones/*.png` | Icônes 192 et 512, versions « maskable » (Android découpe l'icône en rond ou en carré arrondi), icône Apple 180 |

Dans les pages, ajouté à la construction :
- dans le portail, le lien vers le manifeste, `theme-color` clair et sombre, l'icône Apple et l'enregistrement du service worker ;
- dans chaque ressource, seulement l'enregistrement du service worker (une ligne dans le script de la barre « ← Espace cours »). Aucune ligne propre aux ressources n'est touchée.

### Icônes

Elles sont tirées du carnet à signet du logo : carnet d'encre #16151C, signet menthe #B4F5CB, deux lignes papier.
- Icône claire (par défaut) : carnet d'encre sur fond papier #F7F4EE.
- Icône sombre : carnet papier sur fond #121116, signet citron. Elle sert à l'onglet du navigateur en thème sombre. Le manifeste n'accepte qu'une seule icône d'écran d'accueil. Android 13 et plus peut la recolorer seul (icône « monochrome »), iOS peut la teinter.
- Version maskable : le carnet tient dans le cercle central (80 % de la surface), pour qu'Android ne coupe jamais le signet.

## 4. Mise à jour, la règle la plus importante

Un élève ne doit jamais rester sur une vieille version après une publication. Pour cela :

1. **Réseau d'abord pour toutes les pages.** Le portail et les ressources sont toujours demandés en ligne. Si le réseau répond dans les 4 secondes, l'élève voit la nouvelle version, comme aujourd'hui. La copie gardée ne sert que si le réseau ne répond pas.
2. **Version liée à la construction.** `construire.py` calcule une empreinte de tout le contenu publié (12 caractères, par exemple `v-3f9a1c08e2b4`) et l'écrit dans `sw.js`. À chaque publication qui change quelque chose, `sw.js` change donc aussi. Le navigateur vérifie `sw.js` à chaque ouverture du site, sans cache (`updateViaCache: "none"`), et installe tout de suite le nouveau.
3. **Nettoyage.** Le nouveau service worker efface les copies de l'ancienne version (portail, polices, icônes). Les ressources gardées sont rafraîchies à la prochaine ouverture en ligne.
4. **Message « Nouvelle version disponible ».** Il n'apparaît que dans un cas rare : l'élève a ouvert une copie hors connexion, puis le réseau revient. Le bandeau propose « Actualiser » et l'élève choisit le moment, pour ne jamais perdre une réponse en cours. Sur un exercice, la mise à jour attend la prochaine page.

Résultat : avec du réseau, le comportement est le même qu'aujourd'hui. Sans réseau, l'élève a la dernière version qu'il a vue, plutôt qu'une page blanche.

## 5. Ce qui est gardé sur l'appareil

| Gardé | Quand | Taille |
|---|---|---|
| Portail, page hors connexion, manifeste, icônes, 3 polices | À la première visite | environ 0,5 Mo |
| Chaque ressource | Dès qu'elle est ouverte en ligne | 60 Ko en moyenne |
| Les 63 ressources, au maximum | Seulement si toutes ont été ouvertes | environ 5 Mo |

Au total, moins de 6 Mo. C'est moins qu'une seule photo de téléphone. Le navigateur peut vider ce cache s'il manque de place, et cela n'efface jamais la progression : la progression est dans `localStorage`, que le service worker ne touche pas.

Ce qui n'est jamais gardé :
- tout ce qui vient d'une autre adresse (claude.ai, Kahoot, bibliothèques externes) ;
- les ressources jamais ouvertes. Pas de téléchargement en masse, pour économiser les données mobiles.

## 6. Hors connexion, ce que voit l'élève

- Un bandeau discret sous la barre du haut : « Hors connexion. Les ressources déjà ouvertes restent disponibles. » Il est annoncé une fois aux lecteurs d'écran.
- Sur la page de cours, une pastille « Hors connexion » marque les ressources déjà gardées. Elle est visible tout le temps, sobre (icône de téléchargement cochée, plus le mot). Les autres cartes restent visibles, simplement sans pastille.
- Une ressource non gardée ouvre `hors-connexion.html` : « Cette ressource n'est pas encore sur votre appareil. Ouvrez-la une fois avec du réseau pour la garder. » La page liste les ressources disponibles et offre un bouton de retour.
- La progression enregistrée hors connexion reste sur l'appareil, comme aujourd'hui.

## 7. Invitation à installer

- Elle apparaît seulement sur l'accueil, à partir de la deuxième visite, jamais pendant un exercice ni dans une ressource.
- C'est une carte, pas une fenêtre qui bloque l'écran. Elle offre deux choix : « Installer » et « Non merci ».
- Elle remplace l'aide actuelle « Ajouter Espace cours à l'écran d'accueil » et reprend sa clé `espace-cours-ecran-accueil-masque-v1`. Un élève qui a déjà cliqué « Ne plus afficher » ne la reverra donc pas. « Non merci » écrit la même clé, sur l'appareil seulement. Un lien « Installer l'application » reste dans le menu Ressources pour qui change d'avis.
- Android, Chrome et Edge sur ordinateur : le bouton ouvre la boîte d'installation du navigateur.
- iPhone : Safari n'a pas de bouton d'installation. La carte explique en trois pas : « Partager », puis « Sur l'écran d'accueil », puis « Ajouter ». Elle ne s'affiche que dans Safari, pas dans l'application déjà installée.
- Firefox sur ordinateur ne sait pas installer : la carte ne s'affiche pas.

## 8. GitHub Pages et adresse /espace-cours/

- `sw.js` est publié à `https://klaidi-b.github.io/espace-cours/sw.js`. Sa portée est `/espace-cours/` : il ne voit rien d'autre sur `klaidi-b.github.io`.
- Le manifeste a `id`, `start_url` et `scope` à `/espace-cours/`. L'adresse de départ n'ajoute aucun paramètre de suivi.
- Les adresses de toutes les ressources restent identiques, et les liens postés dans Classroom fonctionnent. Ouverts depuis Classroom, ils s'ouvrent dans le navigateur, ou dans l'application installée si Android le propose.
- Le site reste sur la même origine : toute la progression actuelle est lue telle quelle, sauf la limite iPhone du point 9.

## 9. iPhone, limites à connaître

- **Stockage séparé (le point le plus important).** Sur iPhone, l'application ajoutée à l'écran d'accueil a son propre stockage. Une progression faite dans Safari n'apparaît pas dans l'application, et inversement. Sur Android et sur ordinateur, le stockage est partagé.
  - Conseil à donner aux élèves : choisir l'un ou l'autre et s'y tenir.
  - Une solution plus complète serait un bouton « Transférer ma progression » par un code à copier, sans serveur. C'est à décider (voir les décisions).
- Pas de bouton d'installation automatique, il faut passer par « Partager ».
- Pas d'écran de démarrage personnalisé sans fournir une image par taille d'écran. Je propose de ne pas en fournir : iOS affiche un fond uni, puis le portail en moins d'une seconde.
- L'application installée ne subit pas l'effacement après 7 jours. C'est un vrai avantage pour garder la progression.

## 10. Garanties non négociables

- Aucun traceur, aucune statistique d'installation, aucune notification. Le service worker ne fait aucun envoi : il ne fait que lire et garder des fichiers du site.
- Aucune donnée d'élève ne quitte l'appareil. `localStorage` n'est ni lu ni modifié par le service worker.
- Les adresses sont inchangées et aucune page n'est renommée.
- Le contenu caché reste caché : le cache ne garde que ce que le portail publie déjà. Les chapitres masqués ne sont pas dans `docs/`.
- L'artefact claude.ai n'est pas touché. `version_artefact` ne reçoit ni manifeste ni service worker, et `artefact/index.html` reste identique octet pour octet (contrôle à chaque construction).

## 11. Risques et arrêt d'urgence

| Risque | Parade |
|---|---|
| Un élève garde une vieille version | Réseau d'abord, version liée à la construction, vérification de `sw.js` sans cache à chaque visite |
| Un bug dans le service worker | Il ne gère que les pages et fichiers de `/espace-cours/`. En cas d'erreur, il laisse passer la demande au réseau. |
| Il faut tout désactiver | Interrupteur `"application": false` dans `outils/config.json`, puis construire et publier |
| Quelqu'un supprime `sw.js` | À ne jamais faire : l'ancien resterait actif. L'arrêt passe toujours par l'interrupteur. |
| Confusion de progression sur iPhone | Message dans l'invitation iPhone et dans l'aide |
| Mémoire pleine | Le navigateur vide le cache, la progression n'est pas touchée |

Ce que fait l'interrupteur, sans autre intervention : la construction publie alors un `sw.js` d'arrêt. Celui-ci efface toutes les copies, se désinscrit et recharge les pages ouvertes. Le manifeste et les invitations disparaissent. En 24 heures au plus, chaque appareil qui ouvre le site revient au fonctionnement d'aujourd'hui.

## 12. Étapes de construction, après validation

1. Icônes, manifeste et invitation à installer, sans service worker. Tests : installation sur Android et ordinateur, contrastes, carte refusable.
2. Service worker avec réseau d'abord, page hors connexion et pastilles. Tests :
   - mode avion ;
   - publication simulée : deux constructions de suite, la seconde doit remplacer la première sans geste de l'élève ;
   - progression intacte ;
   - artefact identique.
3. Interrupteur d'arrêt, testé une fois pour de vrai sur une construction locale.

## Décisions pour Le K

1. **Écran de démarrage** : fond papier clair avec le carnet d'encre (ma recommandation, c'est l'identité du site) ou fond sombre avec le carnet citron.
2. **Invitation à installer** : dès la deuxième visite (ma recommandation) ou seulement après la première ressource terminée.
3. **iPhone** : prévoir ou non, dans une étape ultérieure, un bouton « Transférer ma progression » entre Safari et l'application installée (par un code à copier, sans serveur).
