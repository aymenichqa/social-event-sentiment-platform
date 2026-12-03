# 00 — Vision du projet Mioevents

**Projet :** Mioevents
**Document :** 00_PROJECT_VISION
**Version :** 1.0 — proposition de référence
**Date :** 03/12/2026
**Rédaction :** Ihssane Moutchou, Aymen Ichqarrane
**Encadrant :** Larhlimi Abderrahim — **Établissement :** EMSI
**Statut :** proposition à valider (voir §13). Aucun document antérieur n'est supprimé ni réécrit.

---

## 1. En une page

Mioevents est un outil qui mesure et explique les réactions du public pendant et après un match de football.

Il collecte des commentaires publics et autorisés, il les nettoie, il prédit un sentiment à trois classes, il extrait les sujets dont on parle (arbitrage, VAR, gardien, penalty, joueur, ambiance), il repère les moments où la conversation s'emballe, et il restitue le tout dans un tableau de bord horodaté.

Le projet est porté par deux étudiants de l'EMSI et doit satisfaire deux modules en parallèle :

- **PFA** — Développement et déploiement d'applications intelligentes : un MVP exécutable et mesuré ;
- **Processus Décisionnel Big Data** : une chaîne Lambda en médaillon (Bronze, Silver, Gold), un modèle Spark MLlib, un DAG Airflow suivi par MLflow, et une restitution Superset avec monitoring Grafana.

Mioevents ne prédit pas le résultat d'un match. Il ne dit pas qui va gagner. Il mesure ce que le public dit, quand il le dit, et à propos de quoi. C'est une nuance que l'on répétera dans chaque document, parce qu'elle définit la frontière du produit et qu'elle évite les promesses intenables.

---

## 2. Le nom et son statut

**Mioevents** est un nom de produit, pas un acronyme : nous ne lui donnons pas de sigle, et nous ne cherchons pas à lui inventer une étymologie savante. « events » désigne l'objet analysé — les matchs — et « Mio » est un préfixe court, lisible, disponible dans la documentation.

Deux points de méthode :

1. Le nom est adopté dans la documentation à partir de ce document.
2. **Le dépôt Git s'appelle encore `social-event-sentiment-platform`.** Nous ne le renommons pas pendant cette mission : c'est une opération à effet de bord (URL distante, clones existants, liens déjà partagés) qui doit être décidée et planifiée, pas improvisée. Voir **DEC-001**.

Conséquence pratique : pendant la transition, les documents de référence vivent dans `docs/`, l'ancien nom reste dans le dépôt et dans l'historique Git, et aucun document antérieur n'est modifié. Cette coexistence est assumée et datée.

---

## 3. Deux modules, un seul projet

| | **Module PFA** | **Module Processus Décisionnel Big Data** |
| :-- | :-- | :-- |
| Objectif | Un MVP exécutable, mesuré, démontrable | Un cadrage décisionnel, une faisabilité et une architecture justifiée |
| Livrable attendu | **L2 « MVP mesuré »** | Fiche de proposition validée, chaîne Lambda jusqu'à Gold, modèle Spark MLlib, rapport de 15 à 20 pages |
| Échéance de travail | 17/12/2026 (fin de la deuxième semaine de travail) | **13/12/2026** (remise du module) ; soutenance à confirmer |
| Preuve de réussite | Démonstration reproductible + premier score mesuré + analyse de trois échecs | Décisions justifiées, alternatives comparées, environnement vérifié |
| Ce qui compte le plus | La vérité de la mesure | La justification des choix |

Les deux cahiers des charges restent **deux documents séparés**. Mioevents doit satisfaire les deux, mais il ne les fusionne pas : un document unique qui prétendrait couvrir les deux modules diluerait les critères d'évaluation et donnerait raison à personne.

Là où les deux se contredisent — et ils se contredisent, nous le verrons au §10 — la réponse n'est pas un compromis flou, mais un **socle commun** et **deux profils d'exécution**. Le socle commun définit les concepts et les contrats. Le profil PFA exécute le strict nécessaire pour mesurer. Le profil Big Data ajoute l'historique, l'orchestration et la restitution décisionnelle.

---

## 4. Le socle commun

Neuf concepts suffisent à décrire tout Mioevents, quel que soit le module qui l'exécute. Les mêmes noms sont utilisés dans la base, dans l'API, dans l'agent et dans les tableaux de bord.

| Concept | Définition | Utilisé par |
| :-- | :-- | :-- |
| **Événement** | Un match : nom, date, compétition, équipes, fenêtre d'analyse | PFA, Big Data |
| **Entité suivie** | Un joueur, une équipe, un hashtag ou un alias que l'on veut suivre | PFA, Big Data |
| **Source** | La provenance configurée d'un lot de commentaires (YouTube, CSV, rejeu) | PFA, Big Data |
| **Lot de collecte** | Une exécution de collecte, avec son statut, son volume et ses erreurs | PFA, Big Data |
| **Commentaire** | Un message public, avec son texte brut, son texte normalisé, sa langue et son empreinte | PFA, Big Data |
| **Analyse** | La prédiction d'un commentaire : sentiment, confiance, version du modèle, thèmes | PFA, Big Data |
| **Fenêtre** | Un intervalle de temps (2 minutes par défaut) avec volume, polarité et score d'anomalie | PFA, Big Data |
| **Alerte** | Un pic confirmé, avec ses sujets, ses extraits et son statut de lecture | PFA, Big Data |
| **Fait de match** | Un but, un carton, une décision VAR, horodaté, pour corréler les pics | PFA, Big Data |

Deux règles de vocabulaire, appliquées partout :

- on parle de **commentaire** et non de « post », parce que l'objet collecté est un commentaire ;
- on parle de **sentiment** (positif / négatif / neutre) et non d'« émotion », parce que la tâche est une classification à trois classes, pas une reconnaissance d'émotions fines.

---

## 5. Les quatre questions auxquelles Mioevents répond

1. **Quel est le climat ?** Quelle est la répartition du sentiment, et comment évolue-t-elle pendant le match ?
2. **De quoi parle-t-on ?** Quels sont les sujets et les mots-clés dominants, et quel est le sentiment associé à chacun ?
3. **Quand la conversation explose-t-elle, et sur quoi ?** Quelles fenêtres sortent de la normale, avec quels sujets et quels extraits ?
4. **Quelle décision cela appuie-t-il ?** (question propre au module Big Data) Quelle action un responsable peut-il justifier avec ces mesures — une prise de parole, un arbitrage éditorial, un renfort de modération ?

La quatrième question est celle qui distingue un tableau de bord d'un outil décisionnel. Elle sera traitée dans `07_BIGDATA_PROPOSAL.md`, et elle ne peut pas être traitée honnêtement sans la mesure de volumétrie.

---

## 6. Utilisateurs et valeur

| Persona | Besoin réel | Ce que Mioevents fournit | Ce qu'il ne fournit pas |
| :-- | :-- | :-- | :-- |
| **Salma**, community manager d'un club | Savoir en fin de match si le ton a viré, et sur quoi, pour préparer la réponse du lendemain | Répartition du sentiment, sujet dominant, extraits représentatifs | Une réponse automatique publiée à sa place |
| **Yassine**, journaliste sportif | Identifier le fait de match qui a le plus fait réagir, chiffres à l'appui | Classement des pics, volume par sujet, comparaison entre deux matchs | Une vérité éditoriale : il reste l'auteur de son article |
| **Nadia**, analyste (fédération, direction sportive) | Comparer les matchs et suivre les joueurs les plus exposés | Séries temporelles, classements, export des agrégats | Un profilage individuel des auteurs de commentaires |
| **Responsable décisionnel** (module Big Data) | Justifier une décision par une mesure reproductible | Indicateurs datés, traçabilité, tableaux de bord décisionnels | Une prévision de performance sportive |

La valeur n'est pas dans le volume collecté. Elle est dans la **réduction du temps entre le pic de conversation et la décision humaine**. Aujourd'hui, ce délai se compte en heures, parce qu'il faut lire à la main ; l'objectif est de le ramener à quelques minutes, sans prétendre à l'instantané.

---

## 7. Ce que Mioevents n'est pas

Cette liste est aussi importante que la précédente : elle protège le planning de dix semaines.

- **Pas un prédicteur de résultat.** Aucune fonction ne dit qui va gagner, ni le score.
- **Pas un outil de modération.** Mioevents ne supprime, ne masque et ne signale pas de commentaire.
- **Pas un remplaçant de Brandwatch ou Talkwalker.** Ces plateformes couvrent des dizaines de sources et des SLA industriels ; Mioevents couvre un match, une source principale et une question de recherche.
- **Pas une collecte exhaustive.** Les quotas d'API et les conditions d'utilisation interdisent toute promesse d'exhaustivité ; nous documentons ce que nous collectons, et ce que nous ne collectons pas.
- **Pas un système temps réel strict.** La cible est une fraîcheur de l'ordre de la minute par lot, pas de la seconde.
- **Pas un SaaS multi-clients.** Un déploiement, un jeu de données, une démonstration.
- **Pas un profileur d'individus.** Aucun nom d'auteur n'est stocké en clair ; l'analyse porte sur des messages agrégés.

---

## 8. Ce que « réussi » veut dire

### 8.1 Au 17/12/2026 — le MVP L2

Le MVP est réussi si, depuis un clone du dépôt, une personne extérieure peut :

1. installer le projet et charger un corpus de démonstration ;
2. collecter réellement une page de commentaires YouTube sur une vidéo publique ;
3. poser une question métier à l'agent et obtenir une réponse appuyée sur des commentaires réels, ou une abstention motivée ;
4. consulter un tableau de bord alimenté par ces données ;
5. lire un premier score mesuré, daté, avec le dataset et la version du modèle utilisés ;
6. lire l'analyse de trois échecs observés, avec leur cause probable.

Le détail exécutable est dans `02_MVP_L2.md`.

### 8.2 Au 13/12/2026 — la remise du module Big Data

Le module est réussi si :

1. la fiche de proposition d'une page a été validée avant le développement ;
2. la chaîne tourne de l'ingestion au tableau de bord, en trois couches Bronze, Silver et Gold ;
3. le choix Lambda est justifié, et la réconciliation entre les deux chemins est testée ;
4. un modèle Spark MLlib est entraîné et évalué, avec du feature engineering ;
5. la volumétrie est estimée dans la fiche puis mesurée dans le rapport ;
6. le modèle de données est commun aux deux modules et documenté ;
7. la gouvernance est démontrée : catalogue, sécurité, RGPD ;
8. les limites — linguistiques, de licence, de volume — sont écrites noir sur blanc.

Le MVP du PFA est évalué séparément le 17/12/2026 (voir §8.1).

---

## 9. Sept principes de travail non négociables

1. **Aucune métrique inventée.** Un chiffre apparaît dans un document seulement s'il a été produit par une exécution, avec sa date, son dataset et sa commande. Sinon, il est écrit « à mesurer ».
2. **Le chemin principal ne simule rien.** La démonstration peut utiliser un rejeu ; le parcours principal, non.
3. **Le brut reste séparé du normalisé.** Le texte d'origine n'est jamais écrasé : il est la preuve de ce que le pipeline a transformé.
4. **Un commentaire non étiqueté n'est pas une donnée d'entraînement.** Le corpus collecté sert à l'inférence et à l'analyse ; le corpus annoté sert à l'apprentissage. Confondre les deux, c'est produire un score qui ne veut rien dire.
5. **Le jeu de test est tenu à l'écart, par événement.** Aucun match du test ne doit apparaître à l'entraînement, sinon la mesure est gonflée.
6. **Une brique n'est « fonctionnelle » que si elle tourne et qu'elle est mesurée.** Une technologie citée dans un document n'est pas une technologie installée.
7. **L'abstention est une fonctionnalité, pas un échec.** Dire « je ne peux pas répondre avec ces données » est un comportement attendu et testé, pas un bug.

---

## 10. Répartition entre les deux modules

Le tableau ci-dessous est la carte de responsabilité du projet. Il sera repris dans `01_REQUIREMENTS.md` et `04_ARCHITECTURE.md`.

| Composant | Module responsable | Statut de la décision |
| :-- | :-- | :-- |
| Collecte YouTube + import CSV | PFA (MVP) | Acquise |
| Prétraitement et identification de langue | PFA (MVP) | Acquise |
| Sentiment à trois classes (baseline + modèle) | PFA (MVP) | Acquise |
| Extraction des sujets et mots-clés | PFA (MVP) | Acquise |
| Fenêtres et détection de pics | PFA (MVP) | Acquise |
| API FastAPI et tableau de bord React | PFA (MVP) | Acquise |
| Agent Mioevents Analyst | PFA (MVP) | Nouvelle — à valider (DEC-009) |
| Historique multi-matchs en trois couches | Big Data | **Imposé par le CDC BD** (§3) ; format Delta/Iceberg à trancher (DEC-056) |
| Ingestion en flux (Kafka Connect, Debezium ou NiFi) | Big Data | **Imposé par le CDC BD** (§1) ; outil à trancher (DEC-057) |
| Capture de changements (source en CDC) | Big Data | **Imposé par le CDC BD** (§2) ; Debezium retenu (DEC-054, tranchée le 03/12) |
| Orchestration (Airflow) | Big Data | **Imposé par le CDC BD** (§1) |
| Qualité automatisée (Great Expectations) | Big Data | **Imposé par le CDC BD** (§1) |
| Traitement distribué (Spark SQL / MLlib) | Big Data | **Imposé par le CDC BD** (§1) |
| Registre de modèles (MLflow) | Big Data | **Imposé par le CDC BD** (§1) |
| Restitution décisionnelle (Superset / Grafana) | Big Data | **Imposé par le CDC BD** (§1) |
| Catalogue, sécurité et RGPD | Big Data | **Imposé par le CDC BD** (§1) ; catalogue à trancher (DEC-055) |

**Comment lire la colonne « statut ».** « Acquise » signifie que la décision est déjà prise et argumentée dans les documents antérieurs ; « Nouvelle » ou « Proposée » signifie qu'elle attend une validation explicite (voir §13). Aucune ligne « proposée » n'est à considérer comme installée.

---

## 11. Gouvernance

| Élément | Règle |
| :-- | :-- |
| Qui décide | L'encadrant pour les décisions de périmètre et d'architecture ; le binôme pour les décisions d'implémentation réversibles |
| Où sont consignées les décisions | Journal des décisions dans `09_RISKS_GOVERNANCE.md`, entrées `DEC-xxx` |
| Comment une décision devient valide | Proposition écrite → discussion → statut « validée » avec la date et le nom de la personne qui valide |
| Rythme de revue | Une revue hebdomadaire avec l'encadrant, une revue quotidienne de quinze minutes dans le binôme |
| Définition de « terminé » | Dans la checklist de `02_MVP_L2.md` §11, reprise par `09_RISKS_GOVERNANCE.md` |
| Gestion des documents | Les anciens documents restent en place et restent lisibles ; toute évolution passe par un nouveau document ou une nouvelle version datée |

**Une règle de rédaction, héritée du travail précédent et maintenue :** les documents sont datés et versionnés, et chaque affirmation forte est soit vérifiée dans le dépôt, soit marquée comme proposition. Un lecteur doit pouvoir distinguer, sans effort, ce qui est constaté de ce qui est proposé.

---

## 12. Glossaire minimal

| Terme | Définition |
| :-- | :-- |
| **Darija** | Arabe dialectal marocain, oral, sans orthographe standardisée |
| **Arabizi** | Écriture de l'arabe en caractères latins avec des chiffres (`3` = ع, `7` = ح, `9` = ق, `5` = خ) |
| **Code-switching** | Mélange de plusieurs langues dans un même message |
| **Macro-F1** | Moyenne non pondérée des F1 par classe ; pénalise l'oubli des classes minoritaires |
| **Baseline** | Modèle de référence simple, servant de point de comparaison obligatoire |
| **Fenêtre** | Intervalle de temps fixe sur lequel on agrège volume et polarité |
| **Pic** | Fenêtre dont le volume dépasse significativement la normale observée |
| **MVP L2** | Le livrable « MVP mesuré » du module PFA, attendu le 17/12/2026 |
| **Abstention** | Réponse explicite « données insuffisantes » au lieu d'une réponse inventée |
| **Lakehouse** | Stockage de fichiers tabulaires (Delta, Iceberg) interrogeable en SQL, avec historique |

---

## 13. Décisions en attente d'approbation

| ID | Question | Options | Qui valide |
| :-- | :-- | :-- | :-- |
| DEC-001 | Renommer le dépôt Git en `mioevents` ? | (a) renommer maintenant, (b) renommer après la soutenance, (c) garder le nom actuel et n'utiliser Mioevents que dans la documentation | Encadrant |
| DEC-002 | Faire de `docs/` la base documentaire de référence ? | **Tranchée par le binôme le 03/12** : (a) oui, `docs/` porte les treize documents de référence, les sept anciens sont regroupés dans `docs/historique/` avec leur texte conservé et leurs liens internes mis à jour | Encadrant |
| DEC-003 | Confirmer la source principale YouTube + import CSV de première classe ? | (a) oui, (b) ajouter X en source secondaire | Encadrant |
| DEC-004 | Confirmer que le corpus d'entraînement reste AfriSenti + corpus football maison ? | (a) oui, (b) ajouter MSAC et DarijaReviews aux métriques principales | Encadrant |
| DEC-005 | Ajouter l'agent Mioevents Analyst au périmètre du MVP L2 ? | (a) oui, deux outils réels minimum, (b) non, le reporter à une extension | Encadrant |
| DEC-006 | Comment concilier le CDC Big Data, qui impose Kafka, Delta et Airflow, et l'architecture MVP qui les refusait ? | (a) deux profils d'exécution avec socle commun (recommandé), (b) architecture unique conforme au CDC Big Data, (c) architecture unique conforme au MVP | Encadrant et enseignant du module |
| DEC-007 | Valider le calendrier de dix journées J1–J10 (04/12 → 17/12) ? | (a) oui, (b) décaler le L2 | Encadrant et binôme |
| DEC-008 | Qui porte quelle partie du binôme sur le module Big Data ? | (a) répartition par composant, (b) répartition par livrable | Encadrant |
| DEC-052 | Le module Big Data est porté par le même binôme : comment répartir les trois lots de rôles du CDC sur deux personnes ? | **Validée par l'enseignant le 03/12/2026** : (a) trois lots répartis et écrits, portés par le binôme | Enseignant du module |
| DEC-053 | Verser le CDC Big Data dans le dépôt pour le citer sans ambiguïté ? | (a) oui, sous `docs/annexes/`, (b) non, conservation par le binôme | Encadrant |
| DEC-010 | Confirmer Lambda comme choix d'architecture, avec ses limites et le test de réconciliation ? | **Tranchée par le binôme** : (a) Lambda retenu, avec le test de réconciliation ; Kappa reste documenté comme repli. Accord de l'enseignant à recueillir | Enseignant du module |
| DEC-021 | Valider la fiche de proposition d'une page avant tout développement ? | (a) oui, après comptage de volumétrie, (b) non, fiche à revoir | Enseignant du module |

**Quatre décisions ont été tranchées le 03/12/2026 par le binôme** : la version de Python (DEC-031), Lambda (DEC-010), la capture de changements (DEC-054) et la base documentaire unifiée sous `docs/` (DEC-002). **DEC-052 est validée par l'enseignant le 03/12/2026** : le format binôme est accepté. Les décisions techniques sont appliquées, réversibles et justifiées dans `12_VISION_DIVISION_CONFORMITE.md` §4 ; leur confirmation par l'enseignant reste à recueillir. Les autres décisions restent des propositions, pas un état acquis.
