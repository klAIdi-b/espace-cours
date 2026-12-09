# Donner envie de revenir et de réviser régulièrement (09.12.2026)

Agent motivation-apprentissage. Propositions seulement, rien n'est implémenté. Maquette interactive à ouvrir dans le navigateur, `rapports/maquettes/maquette-motivation.html` (téléphone d'abord, clair et sombre, rien n'est enregistré).

Méthode. Lecture de `src/portail.html`, de `src/ressources/revisions-espacees.html`, de `outils/couche_ressources.py`, de DESIGN.md, de la direction artistique et du test élève du 09.12.2026. Observation du site en ligne (https://klaidi-b.github.io/espace-cours/) au format 375 × 812 dans le navigateur intégré, accueil et cours B4. Pas d'observation d'élèves réels (`rapports/tests-reels/` absent), donc toutes les réactions d'élèves ci-dessous sont des hypothèses.

## Les cinq constats les plus importants

1. **Gênant. Le site ne dit jamais « c'est le bon jour pour revoir ceci ».** Observé. La page Révisions espacées calcule déjà, pour chaque carte, le jour où elle revient (`k.due = j + INTERVALLES[k.b]`, ligne 747, boîtes de Leitner à 0, 1, 2, 4, 8 et 16 jours) et affiche « Aujourd'hui : N cartes » une fois ouverte. Mais le portail ne lit pas cette page. Sur le site en ligne, `avancement-data` décrit 20 ressources et aucune n'est `revisions-espacees.html` (vérifié dans la page). L'élève doit penser seul à rouvrir la page au bon moment, ce que la recherche décrit justement comme ce que les élèves font mal (ils préfèrent tout revoir d'un coup, Kornell et Bjork 2008). Profils Luca, Noah, Aylin. Proposition 1. Effort M.
2. **Gênant. Ce qui a été fait ne se voit nulle part dans le temps.** Observé. Chaque coche enregistre déjà sa date (`o[k] = jourDe(new Date())`, ligne 1143 de `src/portail.html`), les révisions compactes enregistrent les jours réussis par question (`r.d.push(today())`). Aucune vue ne s'en sert. La « semaine en sept points » de la maquette Carnet vif (`maquette-portail.html`, ligne 89) n'est pas dans le site en ligne (aucune occurrence de « semaine » dans le code du portail en ligne). Profils Inès, Aylin (ne voient pas qu'elles avancent), Sara. Proposition 3. Effort S.
3. **Confort, mais important pour la motivation. Une réussite réelle n'est jamais célébrée, seule la coche déclarée l'est.** Observé. La coche a un petit rebond (`.coche.pop`), « Tout est fait » félicite quand toutes les coches sont posées. Mais un thème réussi ou une question acquise pour de bon (trois jours réussis) ne s'affiche qu'en segments sous la ressource, sans un mot. Or la coche est déclarative, le score est la preuve. Profils Inès (sentiment de compétence), Sara. Proposition 2. Effort S.
4. **Gênant pour Luca. Rien n'aide à répartir les révisions avant une évaluation.** Observé. « Tout est fait » dit « Avant l'évaluation, reprenez une révision ci-dessous », sans dire quand ni combien. La date de l'évaluation n'existe nulle part (ni dans `site.json`, ni côté élève). Supposé, l'élève révise la veille, ce qui donne de moins bons souvenirs à moyen terme que trois courtes séances étalées (Cepeda et al. 2006). Proposition 4. Effort M.
5. **Confort. La carte « Pour commencer » d'un cours tout neuf propose une révision espacée.** Observé sur `#cfc-b4` à 375 px, « Pour commencer, Révisions espacées, chapitre 18 » alors que rien n'est fait (déjà relevé par le test élève, constats 2 et 3). Une répétition espacée n'a de sens qu'après une première rencontre avec la notion. Hors de ma mission directe, à traiter avec le constat 2 du test élève. Effort S.

Autre constat, confort. « Effacer ma progression sur cet appareil » efface coches, récents et classe, mais pas les résultats gardés par les ressources (`rev_*`, `revisions-espacees:v1`, révisions à thèmes). Si les propositions 1 et 2 lisent ces résultats, un élève qui efface verra revenir ses réussites. Il faut décider si « effacer » efface tout (proposé) ou seulement le portail.

## Ce qui motive déjà, profil par profil

| Profil | Ce qui marche déjà (observé) | Ce qui manque (supposé) |
|---|---|---|
| Aylin, 1re AFP | Grande carte menthe « Commencer » sur l'accueil, une seule touche. Coches. | Une raison de revenir un autre jour que le jour du cours. Voir qu'elle a avancé sans avoir à compter. |
| Noah, 2e CFC | « Continuer » en une touche, mention « Nouveau ». | Une petite tâche de 5 minutes faisable dans le tram, prête à l'ouverture. |
| Inès, préqualifiant | Anneau et compte « 1 sur 3 », « Bravo » quand tout est fait. | Des réussites qui reposent sur ce qu'elle a vraiment su faire, pas seulement sur des coches. |
| Luca, 3e CFC | Chapitres repliés, « Vous en êtes ici », segments d'avancement des révisions. | Un plan simple jusqu'à l'évaluation, et savoir ce qui est encore fragile. |
| Sara, maturité | Recherche, révisions à thèmes, défi chronométré. | Savoir ce qui est acquis pour de bon, un mélange de chapitres pour se tester plus fort. |

## Les propositions, classées par effet attendu puis par effort

Règles communes à toutes les propositions
- Tout est calculé sur l'appareil, à partir de ce que le site et les ressources enregistrent déjà. Les nouvelles clés sont préfixées `espace-cours-`, versionnées, jamais de renommage, et effacées par `effacerProgression()`.
- Le site compte ce qui a été fait, jamais ce qui manque. Pas de série, pas de compte à rebours, pas de rouge pour un jour sans travail, pas de comparaison entre élèves, pas de notification.
- Une réussite tient en une ligne. Avec « réduire les animations », rien ne bouge (seul le texte change).

### 1. « À revoir aujourd'hui » sur l'accueil et dans le cours (effet attendu fort, effort M) · recommandée

Ce que c'est. Sous la carte « Votre prochain pas », une ligne ou une petite carte qui dit combien de questions des révisions espacées reviennent aujourd'hui, avec un temps estimé et un bouton « Réviser 5 min ». Quand rien n'est dû, une phrase calme, « Rien à revoir aujourd'hui. Prochaine révision jeudi. » Une séance s'arrête toute seule après 10 questions (la page plafonne déjà à 20, `MAX_SEANCE`), on peut toujours en faire plus mais rien ne pousse à le faire.

Effet attendu. Faire revenir l'élève au bon moment, pour une tâche courte et faisable, où il se teste au lieu de relire. Les deux techniques les mieux établies (récupération en mémoire et espacement) sont mises en avant là où l'élève arrive.

Appuis
- Se tester vaut mieux que relire, à une semaine d'écart (Roediger et Karpicke 2006). Dans des classes réelles, la pratique de récupération profite aux élèves de tous niveaux (Agarwal, Nunes et Blunt 2021).
- Espacer les révisions améliore la rétention, l'intervalle utile grandit avec le délai jusqu'à l'évaluation (Cepeda et al. 2006, 2008). Classées « utilité élevée » par Dunlosky et al. 2013.
- Les élèves jugent à tort que tout revoir d'un coup marche mieux (Kornell et Bjork 2008). Le site doit donc faire le choix de l'espacement pour eux.
- Rétroaction immédiate, centrée sur la tâche (Hattie et Timperley 2007).

Comment. Lecture seule de `revisions-espacees:v1` (cartes dont `b > 0` et `due <= aujourd'hui`, chapitres choisis par l'élève) et des révisions compactes `rev_*` (hypothèse de règle à valider, une question réussie un ou deux jours seulement revient le lendemain du dernier succès). Le bouton ouvre la page avec le chapitre présélectionné (`?chapitre=b4ch18&depuis=cfc-b4`, ce qui règle au passage le constat 3 du test élève). Aucune nouvelle clé. Les identifiants de cartes par chapitre sont relevés à la construction, comme le fait déjà `descripteur_espacees`.

Élève fragile (Aylin, Inès). Une seule action, un nombre petit et un temps court (« 6 questions, environ 4 min »). Une question fausse revient en fin de séance, la page le dit déjà sans reproche. Élève à l'aise (Sara). Après la séance, un lien discret « Continuer avec de nouvelles questions », dans la limite de la page.

Risques. Surcharge si l'élève a choisi beaucoup de chapitres (plafond de 10 affiché, le reste attend sans être signalé comme « en retard »). Découragement si le nombre grandit après une absence (on n'affiche jamais un retard, seulement « aujourd'hui, 10 questions »). Dépendance faible, la tâche est bornée.

Vérifier que ça marche. Sans mesure d'audience. La page enregistre déjà les jours réussis. En classe, Le K peut demander aux élèves volontaires le code de résultats que la page sait déjà produire (« envoyer à l'enseignant », clé `revisions-espacees:enseignant:v1` côté enseignant) et comparer, avant et après, le nombre de jours différents de révision par élève sur trois semaines. Question en classe, « Combien de fois avez-vous révisé depuis lundi ? ».

### 2. Des réussites qui restent, en une ligne (effet attendu moyen à fort, effort S) · recommandée

Ce que c'est. Quand un chapitre est terminé, un thème réussi à 100 % ou une question acquise pour de bon (trois jours réussis, règle des pages), une ligne apparaît une fois à côté de l'élément, coche menthe cerclée d'encre, par exemple « Chapitre 18 terminé » ou « Thème Assurances sociales réussi ». Une page « Mes réussites » (lien en bas de l'accueil) garde la liste datée, groupée par cours, avec des mots précis sur ce qui est su (« Vous savez distinguer chômage conjoncturel et structurel » si le titre du thème le permet, sinon le titre du thème).

Effet attendu. Renforcer le sentiment de compétence, avec une rétroaction informative sur ce qui est maîtrisé, pas un trophée. Rendre visible le progrès, qui est l'un des moteurs les plus forts de l'envie de continuer.

Appuis
- Théorie de l'autodétermination, le sentiment de compétence nourrit la motivation autonome (Ryan et Deci 2000).
- Les récompenses attendues et conditionnées à la tâche peuvent réduire la motivation intrinsèque, tandis qu'une rétroaction informative la soutient (Deci, Koestner et Ryan 1999). D'où des mots qui décrivent la compétence, sans points, badges ni récompense attendue.
- Rétroaction sur la tâche et le processus plutôt que sur la personne (Hattie et Timperley 2007, Kluger et DeNisi 1996 montrent qu'une rétroaction centrée sur le soi peut faire baisser la performance).
- La gamification a un effet positif modeste sur l'apprentissage, très variable selon la conception (Sailer et Homner 2020). Hypothèse retenue, garder seulement l'élément le plus défendable, le retour de progression.

Comment. Les réussites se calculent avec ce que le portail lit déjà (`etatChapitre`, `avancementReel`). Nouvelle clé `espace-cours-reussites-v1`, objet `{ "<cours>/<chapitre ou ressource>/<thème>": "AAAA-MM-JJ" }`, qui garde la date de la première fois pour n'afficher la ligne qu'une fois et dater le carnet. Si une coche est retirée, la réussite reste dans le carnet (on ne retire pas une réussite passée).

Élève fragile. Les premières réussites arrivent tôt (un thème, pas tout le chapitre), la ligne nomme ce qu'elle sait faire. Élève à l'aise. « Acquise pour de bon » demande trois jours, c'est une vraie exigence.

Risques. Inflation si tout devient une réussite (limiter aux trois niveaux ci-dessus). Pas d'animation tapageuse (DESIGN.md interdit « les animations qui récompensent artificiellement »). La ligne ne bloque rien et ne demande aucun clic.

Vérifier. Demander en classe à cinq élèves de montrer « Mes réussites » et de dire ce qu'ils savent faire. Si la phrase ne leur dit rien, revoir les libellés.

### 3. « Ma semaine », sept points et un bilan d'une ligne (effet attendu moyen, effort S) · recommandée

Ce que c'est. Sur l'accueil, sous « À revoir aujourd'hui », la semaine du lundi au dimanche en sept points. Un jour où l'élève a fait quelque chose (coche, question réussie, séance de révision) a un point menthe cerclé d'encre avec une coche. Les autres jours restent de simples ronds au trait, jamais rouges, jamais barrés. Dessous, une ligne qui ne compte que du positif, « Cette semaine, 3 ressources faites et 14 questions réussies ». Le lundi, la semaine recommence sans rien perdre, l'ancienne semaine reste visible dans « Mes réussites » (« Semaine du 30 novembre, 2 jours de travail »).

Effet attendu. Se voir travailler régulièrement, ce qui aide à prendre l'habitude de revenir. Aucune pression quand on saute un jour, puisque la semaine ne casse pas.

Appuis
- Une habitude se forme par la répétition d'un geste dans un même contexte, et sauter une occasion n'empêche pas sa formation (Lally et al. 2009). C'est exactement l'argument contre la série qui se brise.
- Se voir progresser soutient la compétence (Ryan et Deci 2000).
- Choix de la direction artistique validée le 08.12.2026, « La semaine compte ce qui a été fait, jamais ce qui manque ».

Comment. Coches datées déjà présentes dans `espace-cours-faits-v2`. Pour les révisions, nouvelle clé `espace-cours-journal-v1`, objet `{ "AAAA-MM-JJ": {"f": faits, "q": questions réussies, "o": ouvertures} }`, gardé 70 jours au plus puis élagué. Le nombre de questions réussies se lit dans les ressources à l'ouverture du portail (différence avec le dernier relevé), sans modifier les ressources.

Élève fragile. Un seul point suffit à rendre la semaine « habitée ». Pas de seuil, pas d'objectif chiffré imposé. Élève à l'aise. Peut se fixer un rythme (proposition 4).

Risques. Comparaison entre élèves en classe (« j'ai 5 points »). On ne peut pas l'empêcher, mais rien n'est partagé et il n'y a pas de score unique. Fausse impression si l'élève travaille sur papier. La ligne dit « sur ce site » dans le texte d'aide.

Vérifier. Observation en classe, l'élève sait-il dire ce qu'il a fait cette semaine en regardant son téléphone.

### 4. « Avant l'évaluation », un plan en trois courtes séances (effet attendu fort pour Luca, effort M)

Ce que c'est. Dans un cours, un bouton « Préparer l'évaluation ». L'élève (ou Le K dans `site.json`, champ optionnel `evaluation` sur le chapitre) donne la date. Le site propose trois ou quatre séances courtes réparties d'ici là, chacune nommée par ce qu'elle contient (« Mardi, chapitres 18 et 19, révision espacée, 10 min »). L'élève peut ajouter une intention simple, « Quand ? » parmi trois choix (« dans le tram », « après le cours », « le soir »). Les séances faites se cochent, celles manquées glissent au jour suivant sans reproche.

Effet attendu. Transformer « je réviserai » en plan concret, et étaler les révisions au lieu de tout faire la veille.

Appuis
- Espacement, à délai d'évaluation donné, des séances réparties valent mieux qu'une seule séance massée (Cepeda et al. 2006, 2008).
- Les intentions de mise en œuvre (« quand X, je fais Y ») augmentent nettement le passage à l'acte (Gollwitzer et Sheeran 2006, méta-analyse).
- Sentiment d'autonomie, l'élève choisit le moment (Ryan et Deci 2000).
- Pratique de Le K, révision avant évaluation déjà prévue dans les ressources (« Révision générale, défi chronométré »).

Comment. Nouvelle clé `espace-cours-evaluations-v1`, objet `{ "<cours>": {"date": "AAAA-MM-JJ", "quand": "tram", "faites": ["AAAA-MM-JJ"]} }`, effacée une semaine après la date. Si Le K renseigne la date, l'élève n'a rien à saisir.

Élève fragile. Trois séances, pas plus, chacune de 10 minutes. Élève à l'aise. La dernière séance propose le défi chronométré et un mélange de chapitres.

Risques. Anxiété si la date est présentée comme un compte à rebours (on écrit « Évaluation le mardi 16 décembre », jamais « J-5 »). Plan trop rigide (les séances glissent).

Vérifier. Après l'évaluation, question en classe « Combien de séances avez-vous faites ? », et comparaison des résultats entre élèves qui ont utilisé le plan et les autres, avec prudence (ce ne sont pas des groupes au hasard).

### 5. « Mélange », cinq questions de chapitres différents (effet attendu moyen, effort L, plus tard)

Ce que c'est. Une fois deux chapitres commencés, « Mélange de 5 questions » tire des questions de plusieurs chapitres du même cours. Idéal en fin de semaine ou en dernière séance du plan 4.

Appuis. L'entrelacement aide à choisir la bonne méthode face à un problème mélangé (Rohrer et Taylor 2007). Classé « utilité modérée » par Dunlosky et al. 2013.

Pourquoi plus tard. Il faut une banque de questions commune aux pages, aujourd'hui chaque ressource garde les siennes. La révision générale de B4 le fait déjà pour B4. Effort L.

## Ce que je recommande en premier

1. Proposition 1, « À revoir aujourd'hui ». C'est ce qui donne une raison de revenir un autre jour, et c'est ce que la recherche soutient le plus. Les données existent déjà.
2. Proposition 3, « Ma semaine ». Petite, déjà validée dans la direction artistique, et elle rend visible la régularité sans série.
3. Proposition 2, réussites en une ligne. Petite, elle répond au besoin de compétence des élèves fragiles et s'appuie sur les vrais résultats.

## Nouvelles clés localStorage proposées

| Clé | Contenu | Effacée par `effacerProgression()` |
|---|---|---|
| `espace-cours-reussites-v1` | date de la première réussite par chapitre, thème ou question acquise | oui |
| `espace-cours-journal-v1` | activité par jour (faits, questions réussies, ouvertures), 70 jours au plus | oui |
| `espace-cours-evaluations-v1` | date d'évaluation, moment choisi, séances faites, par cours | oui |

Aucune clé existante n'est renommée. Les clés des ressources (`rev_*`, `revisions-espacees:v1`, révisions à thèmes) sont lues, jamais écrites par le portail.

## Ce que montre la maquette

`maquette-motivation.html`, un seul fichier, polices du dépôt (`../../src/polices/`), aucune donnée enregistrée.
- Accueil au téléphone, carte « Votre prochain pas », « À revoir aujourd'hui » (6 questions, environ 4 min), « Ma semaine » en sept points et bilan d'une ligne.
- Une séance de révision de démonstration (trois questions du chapitre 18, contenu d'exemple à remplacer par celui de Le K), correction immédiate « Juste » ou « Faux. Réponse attendue », message sur le jour où la question revient, puis bilan de séance et réussite en une ligne.
- « Mes réussites », liste datée.
- « Préparer l'évaluation », choix de la date et du moment, trois séances réparties.
- Un sélecteur de situation (premier jour, rien à revoir aujourd'hui, avant l'évaluation) et le bouton clair ou sombre. « Réduire les animations » coupe tout mouvement.

## Décisions pour Le K

1. Valider l'ordre 1, 3, 2 (révisions du jour, semaine, réussites), à implémenter en trois lots séparés.
2. Pour le plan d'évaluation, qui donne la date ? Vous, dans le contenu du site (plus simple pour les élèves, une ligne par chapitre), ou l'élève lui-même.
3. « Effacer ma progression » doit-il aussi effacer les résultats gardés par les exercices et révisions ? Je propose oui, avec une phrase de confirmation.

## Observé ou supposé

Observé, le code cité (lignes de `src/portail.html` et de `revisions-espacees.html`), la liste `avancement-data` du site en ligne, la carte « Pour commencer » de B4, l'absence de semaine en points dans le site en ligne. Supposé, toutes les réactions d'élèves et les effets attendus sur ce public précis. Les études citées portent surtout sur des étudiants et des élèves du secondaire, pas sur des apprentis AFP ou CFC en Suisse. Leur transfert est une hypothèse raisonnable, à vérifier en classe.

## Sources

- Agarwal, P. K., Nunes, L. D. et Blunt, J. R. (2021). Retrieval practice consistently benefits student learning, a systematic review of applied research in schools and classrooms. Educational Psychology Review, 33, 1409 à 1453. https://doi.org/10.1007/s10648-021-09595-9
- Cepeda, N. J., Pashler, H., Vul, E., Wixted, J. T. et Rohrer, D. (2006). Distributed practice in verbal recall tasks, a review and quantitative synthesis. Psychological Bulletin, 132(3), 354 à 380. https://doi.org/10.1037/0033-2909.132.3.354
- Cepeda, N. J., Vul, E., Rohrer, D., Wixted, J. T. et Pashler, H. (2008). Spacing effects in learning, a temporal ridgeline of optimal retention. Psychological Science, 19(11), 1095 à 1102. https://doi.org/10.1111/j.1467-9280.2008.02209.x
- Deci, E. L., Koestner, R. et Ryan, R. M. (1999). A meta-analytic review of experiments examining the effects of extrinsic rewards on intrinsic motivation. Psychological Bulletin, 125(6), 627 à 668. https://doi.org/10.1037/0033-2909.125.6.627
- Dunlosky, J., Rawson, K. A., Marsh, E. J., Nathan, M. J. et Willingham, D. T. (2013). Improving students' learning with effective learning techniques. Psychological Science in the Public Interest, 14(1), 4 à 58. https://doi.org/10.1177/1529100612453266
- Gollwitzer, P. M. et Sheeran, P. (2006). Implementation intentions and goal achievement, a meta-analysis of effects and processes. Advances in Experimental Social Psychology, 38, 69 à 119. https://doi.org/10.1016/S0065-2601(06)38002-1
- Hattie, J. et Timperley, H. (2007). The power of feedback. Review of Educational Research, 77(1), 81 à 112. https://doi.org/10.3102/003465430298487
- Kluger, A. N. et DeNisi, A. (1996). The effects of feedback interventions on performance. Psychological Bulletin, 119(2), 254 à 284. https://doi.org/10.1037/0033-2909.119.2.254
- Kornell, N. et Bjork, R. A. (2008). Learning concepts and categories, is spacing the « enemy of induction » ? Psychological Science, 19(6), 585 à 592. https://doi.org/10.1111/j.1467-9280.2008.02127.x
- Lally, P., van Jaarsveld, C. H. M., Potts, H. W. W. et Wardle, J. (2010, en ligne 2009). How are habits formed, modelling habit formation in the real world. European Journal of Social Psychology, 40(6), 998 à 1009. https://doi.org/10.1002/ejsp.674
- Roediger, H. L. et Karpicke, J. D. (2006). Test-enhanced learning, taking memory tests improves long-term retention. Psychological Science, 17(3), 249 à 255. https://doi.org/10.1111/j.1467-9280.2006.01693.x
- Rohrer, D. et Taylor, K. (2007). The shuffling of mathematics problems improves learning. Instructional Science, 35, 481 à 498. https://doi.org/10.1007/s11251-007-9015-8
- Ryan, R. M. et Deci, E. L. (2000). Self-determination theory and the facilitation of intrinsic motivation, social development, and well-being. American Psychologist, 55(1), 68 à 78. https://doi.org/10.1037/0003-066X.55.1.68
- Sailer, M. et Homner, L. (2020). The gamification of learning, a meta-analysis. Educational Psychology Review, 32, 77 à 112. https://doi.org/10.1007/s10648-019-09498-w
- W3C (2023). Web Content Accessibility Guidelines 2.2, critère 2.3.3 Animation from Interactions (niveau AAA, appliqué ici par prudence) et 1.4.3 Contraste minimum. https://www.w3.org/TR/WCAG22/

Références données de mémoire avec leur DOI, à contrôler d'un clic avant de les citer à l'extérieur.
