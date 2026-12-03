# 07 — Cadrage et proposition — module Processus Décisionnel Big Data

**Projet :** Mioevents
**Document :** 07_BIGDATA_PROPOSAL
**Module :** Processus Décisionnel Big Data
**Version :** 2.0 — remplace la proposition du 03/12 fondée sur un CDC non disponible
**Date :** 03/12/2026
**Rédaction :** Ihssane Moutchou, Aymen Ichqarrane
**Encadrant :** Larhlimi Abderrahim — **Établissement :** EMSI
**Statut :** proposition de fiche à soumettre pour validation (voir §2 et §14)

---

## 0. Ce qui change par rapport à la version 1.0

Le cahier des charges du module nous a été transmis le 03/12/2026. Il n'est pas versionné dans le dépôt ; il est conservé par le binôme et cité ici par numéro de section. La version 1.0 de ce document avait été écrite sans lui, et plusieurs de ses affirmations sont maintenant fausses. Les corrections sont assumées, pas masquées.

| Point | Version 1.0 (sans le CDC) | Version 2.0 (avec le CDC) |
| :-- | :-- | :-- |
| Technologies | « Candidats à évaluer », décisions ouvertes | **Imposées** : Kafka Connect, Debezium ou NiFi ; Delta Lake ou Iceberg ; Great Expectations ; Spark SQL ; Spark MLlib ; Airflow ; MLflow ; Superset ; Grafana ; catalogue |
| Lambda ou Kappa | « Hypothèse Kappa à étudier » | **Décision obligatoire** : Lambda ou Kappa, justifiée (§3) |
| Couches | Extension proposée | **Médaillon imposé** : Bronze, Silver, Gold (§4) |
| Source en flux | Non exigée | **Au moins une source en flux ou en CDC** (§5) |
| Volumétrie | « À mesurer » | **Estimée** dans la fiche, puis **mesurée** dans le rapport (§7) |
| Équipe | Binôme | **Trinôme exigé** par le CDC ; le binôme est assumé, les trois lots sont répartis sur deux personnes (§9) |
| Démarrage | Proposition libre | **Fiche d'une page validée avant tout développement** (§2) |
| Livrables | Rapport et démonstration | Cinq livrables imposés, dont `docker-compose`, rapport de 15 à 20 pages et fiche de contribution (§11) |

Autrement dit : la version 1.0 proposait une architecture plausible. La version 2.0 doit livrer une architecture **conforme**. Ce n'est pas la même exigence, et le travail change de nature.

---

## 1. Les exigences du CDC et ce qu'elles imposent à Mioevents

| Exigence du CDC | Ce que cela impose à Mioevents | Statut |
| :-- | :-- | :-- |
| §1 Ingestion en flux avec Kafka Connect, Debezium ou NiFi | Un flux réel doit alimenter la couche Bronze, avec horodatage et source | À construire |
| §1 Lakehouse Delta Lake ou Iceberg | Trois couches médaillon sur un format tabulaire transactionnel | À construire |
| §1 Qualité avec Great Expectations | Contrôles à l'entrée de la couche Silver, bloquants | À construire |
| §1 Cube analytique Spark SQL | Tables Gold interrogeables en SQL distribué | À construire |
| §1 Au moins un modèle Spark MLlib avec feature engineering | Entraînement et évaluation d'un modèle sur les features Gold | À construire |
| §1 DAG Airflow et suivi MLflow | Orchestration de toute la chaîne, expériences tracées | À construire |
| §1 Dashboard Superset et monitoring Grafana | Restitution métier et surveillance temps réel | À construire |
| §1 Catalogue de métadonnées, sécurité, RGPD | Gouvernance documentée, minimisation, rétention | À construire |
| §2 Trinômes avec rôles explicites | Trois lots de rôles, portés par le binôme | **Confirmé le 03/12/2026** : trois lots répartis sur deux personnes, format binôme accepté (§9) |
| §2 Fiche de proposition d'une page validée avant développement | Fiche à soumettre, puis attendre la validation | **Bloquant** |
| §2 Au moins une source en flux ou en CDC | Capture de changements ou flux événementiel réel | À construire (§5) |
| §2 Volume qui justifie un traitement distribué | Volumétrie estimée puis mesurée, seuil écrit | À démontrer (§7) |
| §2 Dimension batch et dimension temps réel | Deux chemins, donc Lambda (ou tout flux, donc Kappa) | Décidé : Lambda (§3) |
| §2 Cas ML exploitable avec Spark MLlib | Un modèle, des features, des métriques | À construire (§6) |
| §2 Faisabilité sur Docker Compose en local | Toute la chaîne démarre sur une machine | Partiellement vérifiée |
| §2 Sujet distinct des autres groupes | Déclaration écrite, accord préalable si proche | À déclarer |
| §3 Lambda ou Kappa justifié | Décision argumentée avec limites | Décidé : Lambda (§3) |
| §3 Médaillon Bronze, Silver, Gold | Trois couches avec contrôles et consommation | À construire (§4) |
| §4.1 README, `docker-compose`, jeu de données ou script | Un clone démarre la chaîne | À construire |
| §4.2 Rapport technique de 15 à 20 pages | Problématique, architecture, résultats, gouvernance, limites | À rédiger |
| §4.3 Support de 10 à 15 diapositives | Support cohérent avec le rapport | À rédiger |
| §4.4 Démonstration en direct de la chaîne complète | De l'ingestion au dashboard, sans simulation | À préparer |
| §4.5 Fiche de contribution individuelle | Qui a fait quoi, par périmètre réel | À remplir |

---

## 2. La fiche de proposition d'une page, prête à soumettre

Le CDC exige une fiche d'une page, remise **avant** tout développement, et validée. La voici, avec ses six rubriques. Une seule case reste à compléter par un comptage : la volumétrie estimée (§2.2).

### 2.1 Titre et problème métier

**Titre.** Mioevents — mesure et explication de la perception du public pendant un match de football, de l'ingestion à la restitution décisionnelle.

**Problème métier.** Un club, un média ou une fédération dispose de milliers de commentaires publics pendant un match, en darija, en arabizi, en français et en anglais, et ne peut ni les lire, ni les mesurer, ni expliquer sur quoi le ton monte. Les outils commerciaux couvrent mal la darija et coûtent trop cher pour un club de Botola. La conséquence est un délai de plusieurs heures entre le pic de conversation et la décision humaine, et une réaction qui arrive après la polémique.

**Décisions appuyées.** Prioriser une prise de parole ; cibler le sujet d'une réponse ; déclencher une alerte quand la conversation sort de la normale ; décider de publier ou non un indicateur selon la qualité des données.

### 2.2 Sources, nature, volumétrie estimée et mode d'accès

| Source | Nature | Mode d'accès | Rôle | Volume |
| :-- | :-- | :-- | :-- | :-- |
| YouTube Data API | Commentaires publics de vidéos | API REST, interrogation planifiée | Source principale du parcours | Estimé, voir ci-dessous |
| Fichiers CSV | Exports autorisés et corpus de démonstration | Fichiers | Source de secours et rejeu | Estimé, voir ci-dessous |
| Base de service PostgreSQL | Commentaires et analyses du produit | **Capture de changements (CDC)** | Source en CDC exigée par le CDC §2 | Proportionnel au flux |
| Chronologies de match | Faits de match horodatés | Fichiers | Corrélation pics ↔ faits | Quelques dizaines de lignes par match |

**Volumétrie estimée — méthode, pas chiffre inventé.** L'estimation se calcule par `commentaires par vidéo × vidéos par match × matchs suivis`, et par `octets par commentaire × commentaires`. Les deux entrées sont obtenues par un comptage sur trois vidéos publiques, prévu le 7 décembre. **Aucune valeur n'est écrite dans cette fiche avant ce comptage** : une estimation sans mesure est un chiffre inventé, et le CDC demande une volumétrie estimée, pas une volumétrie rêvée.

**Conséquence assumée.** La fiche sera soumise avec la méthode et l'ordre de grandeur issus du comptage du 7 décembre. Si le comptage n'a pas eu lieu, la fiche sera soumise avec la mention « volumétrie à estimer », et non avec un chiffre de complaisance.

### 2.3 Architecture : Lambda, et pourquoi

**Décision retenue le 03/12/2026 : Lambda**, avec deux chemins et une réconciliation dans la couche Gold (DEC-010).

Quatre arguments, dans l'ordre de force :

1. **Le passé n'est pas dans un journal.** Kappa suppose que tout est flux et que le retraitement rejoue le journal. Or les commentaires des matchs déjà joués n'ont jamais transité par notre flux : ils ont été collectés par interrogation et stockés en fichiers. Un journal ne peut pas rejouer ce qui n'y est jamais entré. Kappa seul laisserait donc l'historique hors du dispositif, ce qui contredit la dimension batch exigée par le CDC §2.
2. **Le quota interdit de rejouer l'historique depuis la source.** Recollecter une saison depuis l'API à chaque changement de logique est impossible avec le quota standard. Le chemin batch doit donc lire l'historique stocké, pas la source.
3. **Le cas métier a bien deux dimensions.** Une saison à analyser (batch) et un match en cours à surveiller (speed). C'est exactement le cas « gros historique + besoin de faible latence » du tableau du CDC §3.
4. **La réconciliation est démontrable.** Comparer, sur une même fenêtre, l'agrégat calculé par le chemin batch et celui calculé par le chemin speed est un test observable en soutenance. C'est la preuve exigée par le CDC §3.

**Risque du choix, et sa réponse.** Lambda duplique la logique métier dans deux codes, et le CDC le signale explicitement. Réponse : une **seule bibliothèque de transformation**, appelée par les deux chemins, et un **test de réconciliation** dans Gold sur trois fenêtres, dont une avec un pic. Si les deux chemins divergent, le test échoue et la publication est bloquée.

### 2.4 Question prédictive et indicateurs de décision

**Question analytique principale.** Quels sujets et quelles entités concentrent le sentiment négatif pendant un match, et à quel moment la conversation sort-elle de la normale ?

**Question prédictive (ML).** Prédire le sentiment à trois classes d'un commentaire de match, à partir de son texte et de son contexte de fenêtre, avec un modèle Spark MLlib.

**Indicateurs de décision.**

| # | Indicateur | Décision appuyée | Source |
| :-: | :-- | :-- | :-- |
| I1 | Volume de commentaires par fenêtre de deux minutes | Réagir à un pic | Gold |
| I2 | Part de sentiment négatif par fenêtre | Prioriser une réponse | Gold |
| I3 | Part du sujet dominant dans le volume | Cibler le message | Gold |
| I4 | Classement des entités par volume et part de négatif | Cadrer la communication | Gold |
| I5 | Score d'anomalie par fenêtre | Déclencher une alerte | Gold |
| I6 | Taux de qualité par lot | Publier ou non un indicateur | Silver et Gold |
| I7 | Latence de bout en bout et fraîcheur | Valider la promesse de délai | Grafana |
| I8 | Couverture linguistique par langue et script | Interpréter avec prudence | Silver |

### 2.5 Données personnelles et mesures RGPD

| Principe RGPD | Mesure appliquée dans Mioevents |
| :-- | :-- |
| Base légale et finalité | Contenus publics, finalité de recherche académique, documentée par source |
| Minimisation | Aucun nom d'auteur : identifiant haché avec sel ; pas de profil, pas de ciblage |
| Limitation de conservation | Commentaires bruts purgés à 90 jours ; agrégats conservés |
| Sécurité | Secrets par variables d'environnement, aucun texte brut versionné, accès local |
| Droits des personnes | Suppression à la source répercutée à la resynchronisation ; procédure écrite |
| Sous-traitance et transferts | Aucun transfert vers un tiers ; modèles publics utilisés localement |
| Équivalence locale | Loi 09-08 sur la protection des données personnelles : mêmes principes de minimisation et de durée, mention explicite dans le rapport |

**Une nuance à écrire.** Mioevents n'est pas un traitement de données personnelles au sens d'un profilage : il agrège des messages publics. Cela ne dispense ni de la minimisation, ni de la durée de conservation, ni de la documentation.

### 2.6 Répartition des rôles et stack

Le CDC prévoit un trinôme et trois lots de rôles. Le projet est porté par le binôme, **format confirmé par l'enseignant le 03/12/2026** : les trois lots sont répartis sur deux personnes, comme précisé au §9. Le découpage ci-dessous reste celui des rôles, et non celui des personnes.

| Lot | Rôles du CDC | Ce que cela couvre dans Mioevents |
| :-- | :-- | :-- |
| **A** | Ingestion, lakehouse et qualité | Connecteurs, flux et CDC, Bronze, Silver, contrôles Great Expectations |
| **B** | Analytics et ML | Cube Spark SQL, features, modèle Spark MLlib, évaluation |
| **C** | Orchestration, visualisation et gouvernance | DAG Airflow, MLflow, Superset, Grafana, catalogue, sécurité et RGPD |

**Stack envisagée, conforme au CDC.**

| Besoin | Outil imposé ou retenu |
| :-- | :-- |
| Ingestion en flux | Kafka Connect, Debezium ou NiFi |
| Capture de changements | Debezium sur la base de service |
| Stockage lakehouse | Delta Lake ou Iceberg (à trancher, DEC-056) |
| Qualité | Great Expectations |
| Cube analytique | Spark SQL |
| Modèle | Spark MLlib |
| Orchestration | Airflow |
| Suivi d'expériences | MLflow |
| Tableau de bord métier | Superset |
| Monitoring temps réel | Grafana |
| Catalogue | Catalogue de métadonnées (à trancher, DEC-055) |
| Conteneurs | Docker Compose |

---

## 3. Architecture Lambda, et sa justification

```mermaid
flowchart LR
    subgraph SRC["Sources"]
        YT["YouTube Data API<br/>interrogation planifiée"]
        CSV["Fichiers CSV<br/>historique et rejeu"]
        PGC["Base de service<br/>capture de changements"]
    end

    subgraph BATCH["Chemin batch — historique"]
        B1["Lecture de l'historique stocké"]
        B2["Transformation partagée"]
    end

    subgraph SPEED["Chemin speed — match en cours"]
        S1["Flux du match"]
        S2["Transformation partagée"]
    end

    subgraph MED["Médaillon"]
        BRONZE[("Bronze<br/>brut, horodaté, source")]
        SILVER[("Silver<br/>nettoyé, dédupliqué, typé")]
        GOLD[("Gold<br/>cube, features, indicateurs")]
    end

    YT --> B1
    CSV --> B1
    PGC --> S1
    B1 --> B2
    S1 --> S2
    B2 --> BRONZE
    S2 --> BRONZE
    BRONZE --> SILVER
    SILVER --> GOLD
```

| Couche | Contenu | Contrôle | Consommateur |
| :-- | :-- | :-- | :-- |
| **Bronze** | Données brutes telles que reçues, horodatage d'ingestion, source, sans perte | Aucun ; conservation intégrale | Chemin batch et chemin speed |
| **Silver** | Données nettoyées, dédupliquées, typées, conformes | Great Expectations à l'entrée | Gold, modèle |
| **Gold** | Cube analytique, features ML, indicateurs | Réconciliation batch / speed | Spark SQL, MLlib, Superset, Grafana |

**La règle de réconciliation, écrite pour être testée.** Sur une même fenêtre de deux minutes, l'agrégat produit par le chemin batch et celui produit par le chemin speed doivent être identiques à la tolérance près, et la différence doit être expliquée si elle existe. Un écart non expliqué bloque la publication de la fenêtre dans Gold.

---

## 4. La chaîne complète

```mermaid
flowchart TB
    SRC["Sources<br/>API, fichiers, base de service"] --> ING["Ingestion<br/>Kafka Connect, Debezium ou NiFi"]
    ING --> BRONZE[("Bronze")]
    BRONZE --> GE["Great Expectations<br/>contrôles bloquants"]
    GE --> SILVER[("Silver")]
    SILVER --> SPARK["Spark SQL<br/>cube et features"]
    SPARK --> GOLD[("Gold")]
    GOLD --> ML["Spark MLlib<br/>modèle de sentiment"]
    ML --> MLF["MLflow<br/>paramètres, métriques, artefacts"]
    GOLD --> SUP["Superset<br/>tableau de bord métier"]
    GOLD --> GRAF["Grafana<br/>latence, fraîcheur, volume"]
    AIR["Airflow<br/>DAG de bout en bout"] -.-> ING
    AIR -.-> GE
    AIR -.-> SPARK
    AIR -.-> ML
    AIR -.-> SUP
    CAT["Catalogue de métadonnées"] -.-> GOLD
```

**Ce que ce schéma doit rendre impossible.** Qu'un indicateur arrive dans un tableau de bord sans être passé par Bronze, Silver, Gold et un contrôle de qualité. C'est la propriété que la démonstration doit montrer, pas seulement décrire.

---

## 5. La source en flux ou en CDC

Le CDC §2 exige au moins une source en flux ou en CDC. C'est une exigence que Mioevents ne satisfait pas naturellement : l'API YouTube est **interrogée périodiquement**, ce n'est pas un flux, et l'appeler « flux » serait faux.

| Option | Ce que c'est réellement | Avantage | Limite | Décision |
| :-- | :-- | :-- | :-- | :-- |
| **A. Debezium sur la base de service** | Une vraie capture de changements | Ne dépend pas du quota ; chaque commentaire collecté devient un événement ; rejouable | Ne capte que ce que le produit a déjà écrit | **Retenue** |
| **B. Producteur Kafka alimenté par l'interrogation** | Une interrogation transformée en événements | Alimente le flux en continu | Ce n'est pas une source en flux : c'est un pont | Complément, présenté comme tel |
| **C. Flux événementiel externe** | Un flux réel d'une plateforme | Conforme sans réserve | Aucun accès public stable identifié à ce jour | Non retenue |
| **D. Rejeu de fichiers horodatés** | Un rejeu | Fonctionne hors ligne | Ce n'est pas un flux | Démonstration seulement |

**Pourquoi A.** Parce que c'est la seule option qui soit **réellement** du CDC, qui ne dépende pas d'un quota, et qui s'intègre au produit existant : la collecte écrit en base, la capture propage, le médaillon traite. Elle est aussi démontrable : on insère une ligne, on la voit arriver en Bronze.

**À ne pas confondre.** Le flux du match en cours (chemin speed) et la capture de changements sont deux choses différentes. La capture est réactive et liée au produit ; le flux du match est un chemin de traitement. Les deux peuvent coexister, et le rapport doit dire laquelle alimente quoi.

---

## 6. Le cas ML avec Spark MLlib

| Élément | Contenu |
| :-- | :-- |
| Cible | Sentiment à trois classes |
| Features de texte | TF-IDF sur mots et sur n-grammes de caractères, longueur, emojis, intensité |
| Features de langue | Langue détectée, script (arabe, latin, mixte) |
| Features d'entité | Mention d'un joueur, d'une équipe, d'un mot-dièse |
| Features de fenêtre | Volume de la fenêtre précédente, part de négatif précédente, score d'anomalie |
| Jeu d'entraînement | Corpus darija annoté, plus corpus football annoté |
| Jeu de test | Test officiel darija et test par match, tenus à l'écart |
| Métriques | Macro-F1, F1 par classe, matrice de confusion, intervalle bootstrap |
| Comparaison | Même test que la baseline du module PFA, sur les mêmes exemples |
| Seuil | Seuils minimaux du CDC PFA : 0,50 pour la baseline et 0,60 pour le modèle retenu sur le test darija, 0,55 sur le test football |

**Ce que le feature engineering doit démontrer.** Que le contexte de fenêtre apporte quelque chose au texte seul. La comparaison est donc explicite : modèle texte seul contre modèle texte et fenêtre, sur le même test. Si le gain est nul, le rapport le dit, et ce n'est pas un échec : c'est un résultat.

**Ce que MLlib ne remplace pas.** Le modèle du module PFA reste la référence produit. MLlib est la démonstration exigée par le CDC, sur les mêmes données et les mêmes métriques, pour montrer que la chaîne distribue l'apprentissage et pas seulement le stockage.

---

## 7. Volumétrie : estimée dans la fiche, mesurée dans le rapport

| Grandeur | Méthode | Estimation pour la fiche | Valeur mesurée |
| :-- | :-- | :-- | :-- |
| Commentaires par vidéo | Comptage sur trois vidéos | Après comptage du 7 décembre | à mesurer |
| Commentaires par match | Comptage des lots d'un match | Après comptage du 7 décembre | à mesurer |
| Commentaires par saison | Par match × matchs suivis | Produit des deux lignes ci-dessus | à mesurer |
| Octets par commentaire | Moyenne sur 1 000 commentaires | Après échantillonnage | à mesurer |
| Volume total d'une saison | Commentaires × octets | Produit | à mesurer |
| Débit maximal observé | Comptage par minute pendant un pic | Après observation d'un pic | à mesurer |
| Taux de doublons | Doublons / lignes reçues | Après import d'un lot réel | à mesurer |
| Taux d'invalidité | Lignes rejetées / lignes reçues | Après contrôle Great Expectations | à mesurer |

**Deux règles, et elles ne se contredisent pas.** Le CDC demande une **estimation** dans la fiche : nous fournissons une estimation avec sa méthode et ses hypothèses, datée. Le rapport demande des **mesures** : nous fournissons des valeurs mesurées, avec la commande. Ce qui est interdit, c'est de présenter une estimation comme une mesure, ou une mesure comme une estimation.

**Le seuil qui décide de l'architecture.** Si le volume mesuré reste sous la capacité d'un seul nœud, la partie distribuée est **justifiée par la démonstration**, pas par le volume. Le rapport doit alors le dire : la chaîne est distribuée parce que le CDC l'exige et parce que la démonstration le prouve, pas parce que le volume l'impose. C'est une nuance honnête, et elle doit apparaître dans les limites.

---

## 8. Gouvernance : catalogue, sécurité, RGPD

| Élément | Exigence | Mise en œuvre prévue | Statut |
| :-- | :-- | :-- | :-- |
| **Catalogue de métadonnées** | Décrire les tables Gold : propriétaire, description, lignage, fraîcheur | Catalogue à trancher (DEC-055) ; minimum : table de descriptions versionnée et lignage documenté | À construire |
| Sécurité des secrets | Aucune clé dans le dépôt | Variables d'environnement, fichier d'exemple sans valeur | Règle acquise |
| Contrôle d'accès | Écritures protégées, lectures locales | Clé d'administration sur les écritures | Règle acquise |
| Minimisation | Aucun identifiant d'auteur en clair | Empreinte hachée, pas de profil | Règle acquise |
| Rétention | Brut purgé à 90 jours | Script de purge planifié dans le DAG | À construire |
| Droits des personnes | Suppression à la source répercutée | Resynchronisation et purge documentées | À construire |
| Documentation RGPD | Base légale, finalité, durée, destinataires | Chapitre du rapport, avec équivalence loi 09-08 | À rédiger |

**Ce que la gouvernance ne doit pas être.** Une page de principes. Un catalogue sans entrée, une rétention sans script et un lignage sans schéma sont des intentions. La démonstration doit montrer une entrée de catalogue, une purge qui s'exécute et un lignage visible.

---

## 9. L'équipe : un binôme, trois lots de rôles

**Le fait.** Les deux modules sont portés par le même binôme : Ihssane Moutchou et Aymen Ichqarrane. Le CDC Big Data décrit un trinôme et trois lots de rôles. Nous assumons le binôme : ce n'est pas un conflit à résoudre, c'est un choix annoncé — et **confirmé par l'enseignant le 03/12/2026**.

| Lot | Rôles du CDC | Ce que cela couvre dans Mioevents | Portage |
| :-- | :-- | :-- | :-- |
| **A** | Ingestion, lakehouse et qualité | Connecteurs, capture de changements, Bronze, Silver, Great Expectations | Un porteur |
| **B** | Analytics et ML | Cube Spark SQL, features, modèle Spark MLlib, évaluation | L'autre porteur |
| **C** | Orchestration, visualisation et gouvernance | DAG Airflow, MLflow, Superset, Grafana, catalogue, sécurité et RGPD | **Partagé** : la charge est répartie par composant, et écrite |

**Ce que nous disons à l'enseignant, sans détour.** « Nous sommes deux, et nous portons les trois lots. Le lot C est partagé : Airflow et MLflow d'un côté, Superset, Grafana et gouvernance de l'autre. La répartition nominative est écrite dans la fiche de proposition et dans la fiche de contribution individuelle. » Cette phrase vaut mieux qu'un trinôme de façade où le troisième nom ne produit rien. **Réponse obtenue le 03/12/2026 : accord sur le format binôme et sur la répartition.**

**Ce que ce choix coûte.** Le lot C est le plus lourd en nombre d'outils, et il tombe en fin de parcours, quand le temps est le plus rare. Deux réponses : le lot C est préparé tôt — Airflow et MLflow dès que Bronze existe —, et son périmètre peut être réduit à un DAG et deux tableaux de bord, sans que la chaîne cesse d'être démontrable.

**Un point à ne pas oublier.** L'historique Git ne contient aujourd'hui qu'un seul auteur. La fiche de contribution individuelle exige « qui a fait quoi » : elle doit être remplie honnêtement, et les commits suivants doivent venir des deux comptes.

---

## 10. Conformité au §2 du CDC : auto-évaluation

Le CDC énumère cinq critères pour valider un sujet. Nous les reprenons un par un, sans nous déclarer conformes par avance.

| Critère du CDC §2 | État au 03/12/2026 | Ce qu'il faut faire |
| :-- | :-- | :-- |
| Données réelles ou réalistes, volume justifiant un traitement distribué | Données réelles accessibles, volume **non mesuré** | Comptage le 7 décembre, seuil écrit dans la fiche |
| Dimension batch et dimension temps réel | Batch par historique, temps réel par le match en cours | Décision Lambda et réconciliation testée |
| Cas ML exploitable avec Spark MLlib | Proposé, non entraîné | Features Gold, entraînement, métriques |
| Faisabilité sur Docker Compose en local | Conteneurs 29.9.3 et Java 21 présents ; Python 3.14.4 retenu (supporté par PySpark 4.3.0) ; briques non installées | Écrire le `docker-compose`, démarrer la chaîne |
| Sujet distinct des autres groupes | Non vérifié | Déclaration écrite, accord préalable si un groupe est proche |

**Ce que cette auto-évaluation dit.** Trois critères sur cinq sont crédibles mais non prouvés, un est écrit sans être installé (la chaîne, DEC-010 et DEC-054), et un dépend d'une information que nous n'avons pas (les autres groupes). La fiche de proposition doit refléter cela, pas annoncer une conformité complète.

---

## 11. Livrables du CDC et leur état

| # | Livrable exigé | État au 03/12/2026 | Échéance |
| :-: | :-- | :-- | :-- |
| 1 | Dépôt Git avec README, `docker-compose` et jeu de données ou script de génération | README existant ; `docker-compose` et jeu de démonstration absents | **13/12/2026** |
| 2 | Rapport technique de 15 à 20 pages | Documents de cadrage existants ; rapport non rédigé | **12/12/2026** |
| 3 | Support de soutenance de 10 à 15 diapositives | Absent | **12/12/2026** |
| 4 | Démonstration en direct de la chaîne complète | Absente | **13/12/2026**, répétée le 12/12 |
| 5 | Fiche de contribution individuelle | Absente | **13/12/2026**, avec les noms réels |

---

## 12. Planning du module

Aligné sur `08_ROADMAP.md`. Le module Big Data est dû le **13/12/2026** : il est prioritaire du 04 au 13/12, puis le PFA prend le relais du 14 au 17/12. Les jours J1 à J10 ci-dessous correspondent au 04/12 → 13/12.

| Jour | Date | Module Big Data | Livrable |
| :-: | :-- | :-- | :-- |
| J1 | 04/12 | Rédiger et envoyer la fiche ; préparer l'environnement Docker | Fiche soumise, note d'environnement |
| J2 | 05/12 | Schéma, jeu de démonstration, preuve CDC : une ligne arrive dans Kafka | Preuve CDC datée |
| J3 | 06/12 | Normalisation et baseline (socle partagé) ; écriture de Bronze | Premier score, un lot en Bronze |
| J4 | 07/12 | Compter la volumétrie, compléter la fiche ; Silver et Great Expectations | Volumétrie mesurée, lot conforme en Silver |
| J5 | 08/12 | Gold : cube Spark SQL, trois indicateurs | Cube interrogeable |
| J6 | 09/12 | MLlib et MLflow : features, modèle, métriques | Modèle entraîné et tracé |
| J7 | 10/12 | Airflow : un DAG de l'ingestion à Gold | DAG exécuté de bout en bout |
| J8 | 11/12 | Superset, Grafana, catalogue et purge RGPD | Deux tableaux de bord, purge tracée |
| J9 | 12/12 | Rapport, support, répétition, fiches de contribution | Livrables 2 à 5 prêts |
| J10 | 13/12 | Démonstration finale et remise | Chaîne démontrée, dépôt à jour |

**Une contrainte de calendrier à assumer.** Cette chaîne est ambitieuse pour la période. Si elle ne tient pas, le repli consiste à livrer la chaîne jusqu'à Gold avec un seul indicateur, et à écrire clairement que Superset, Grafana et MLflow sont partiels. Un repli déclaré vaut mieux qu'une chaîne annoncée et absente.

---

## 13. Limites de cette proposition

| Limite | Effet |
| :-- | :-- |
| La volumétrie n'est pas encore mesurée | Le caractère « distribué justifié » n'est pas démontré |
| Aucune brique n'est installée | L'architecture est proposée, pas prouvée |
| Le binôme porte trois lots de rôles | La charge du lot C est la plus exposée au retard |
| La version de Python n'est pas tranchée | L'installation des briques peut échouer |
| Le catalogue n'est pas choisi | La gouvernance n'a pas d'outil |
| Le sujet n'est pas déclaré distinct | Un doublon avec un autre groupe reste possible |
| Le CDC n'est pas versionné dans le dépôt | La citation par section dépend du document conservé par le binôme |

---

## 14. Décisions en attente d'approbation

| ID | Question | Qui valide |
| :-- | :-- | :-- |
| DEC-010 | Confirmer Lambda comme choix, avec ses limites écrites | **Tranchée par le binôme** : Lambda retenu, test de réconciliation ; Kappa en repli | Enseignant du module |
| DEC-021 | Valider la fiche de proposition d'une page avant tout développement | Enseignant du module |
| DEC-052 | Annoncer le binôme à l'enseignant et confirmer la répartition des trois lots sur deux personnes | Enseignant du module |
| DEC-053 | Verser le CDC Big Data dans le dépôt, sous `docs/annexes/`, pour le citer sans ambiguïté | Encadrant |
| DEC-054 | Confirmer Debezium sur la base de service comme source en CDC | **Tranchée par le binôme** : Debezium retenu, repli « boîte d'envoi » | Enseignant du module |
| DEC-055 | Trancher le catalogue de métadonnées | Enseignant du module |
| DEC-056 | Trancher le stockage historique : Delta Lake ou Iceberg | Enseignant du module |
| DEC-057 | Trancher l'outil d'ingestion : Kafka Connect, Debezium seul, ou NiFi | Enseignant du module |
| DEC-058 | Confirmer la priorité du MVP L2 jusqu'au 17/12, puis bascule sur la chaîne Big Data | Encadrant et enseignant du module |

**Les trois questions à poser en premier.** Première : le binôme est-il accepté pour le module, avec les trois lots répartis sur deux personnes ? Deuxième : Lambda est-il accepté, compte tenu de la duplication de logique et du test de réconciliation proposé ? Troisième : le CDC demande « au moins une source en flux ou en CDC » — la capture de changements sur notre base de service est-elle acceptée comme source en CDC, ou faut-il un flux externe ?

Tant que ces trois réponses ne sont pas écrites, la fiche de proposition n'est pas soumise, et **aucune ligne de code du module Big Data n'est écrite**.
