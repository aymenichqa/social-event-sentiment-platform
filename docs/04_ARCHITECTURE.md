# 04 — Architecture commune de Mioevents

**Projet :** Mioevents
**Document :** 04_ARCHITECTURE
**Version :** 1.0 — proposition de référence
**Date :** 03/12/2026
**Rédaction :** Ihssane Moutchou, Aymen Ichqarrane
**Encadrant :** Larhlimi Abderrahim — **Établissement :** EMSI
**Statut :** proposition à valider (voir §12)

---

## 1. Le problème que ce document doit résoudre

Trois documents se contredisent, et la contradiction est réelle.

- `docs/historique/03_architecture_et_conception.md` refuse explicitement les microservices, Kafka, Kubernetes, l'entrepôt de données et le stockage vectoriel, et diffère l'orchestrateur de traitements.
- Le cahier des charges du module Big Data, transmis le 03/12/2026, **impose** Kafka Connect, Debezium ou NiFi pour l'ingestion, Delta Lake ou Iceberg pour le stockage, Great Expectations pour la qualité, Spark SQL pour le cube, Spark MLlib pour un modèle, Airflow et MLflow pour l'orchestration et le suivi, Superset et Grafana pour la restitution, plus un catalogue, la sécurité et le RGPD.
- Ce même CDC impose une architecture **Lambda ou Kappa**, organisée en trois couches médaillon, et trois lots de rôles ; le projet est porté par le binôme, ces trois lots sont répartis sur deux personnes et annoncés à l'enseignant.

Les trois ne peuvent pas être vrais en même temps sur le même périmètre. La réponse n'est ni de renier l'architecture MVP, ni d'ignorer le CDC : c'est de **séparer deux profils d'exécution** et de **définir un socle commun**.

| | **Profil PFA (MVP)** | **Profil Big Data** |
| :-- | :-- | :-- |
| Objectif | Mesurer et démontrer | Historiser et décider |
| Volume visé | Un match, quelques milliers de commentaires | Plusieurs matchs, une saison |
| Exécution | Un processus applicatif, base unique | Traitements planifiés, stockage historique |
| Latence | Minute par lot | Heure ou journée par traitement |
| Complexité acceptée | Faible, une commande de démarrage | Moyenne, environnement local vérifié |
| Ce qui est partagé | Concepts, modèle de données, contrats, vocabulaire | Idem |

**Ce que cette séparation n'est pas.** Ce n'est pas « le MVP d'un côté, le Big Data plus tard et peut-être jamais ». Les deux profils partagent le même modèle de données et les mêmes contrats, et le profil Big Data doit prouver sa faisabilité pendant le projet, pas après.

---

## 2. C4 niveau 1 — contexte de Mioevents

```mermaid
flowchart LR
    CM["Community manager"]
    JR["Journaliste sportif"]
    AN["Analyste fédération"]
    RESP["Responsable décisionnel"]

    subgraph MIO["Mioevents"]
        PROD["Produit analytique<br/>collecte, analyse, restitution"]
        DEC["Restitution décisionnelle<br/>historique, indicateurs, qualité"]
    end

    YT["YouTube Data API<br/>commentaires publics"]
    CSV["Fichiers CSV<br/>import et rejeu"]
    HF["Modèles pré-entraînés publics"]
    LS["Outil d'annotation"]
    SPORT["Chronologies de match"]

    CM --> PROD
    JR --> PROD
    AN --> PROD
    RESP --> DEC

    YT --> PROD
    CSV --> PROD
    CSV --> DEC
    HF --> PROD
    LS --> PROD
    SPORT --> PROD

    PROD --> DEC
```

**Deux frontières à tenir.** Mioevents lit et analyse ; il n'écrit jamais vers une plateforme sociale. Et Mioevents ne remplace pas une plateforme de veille commerciale : il couvre un match, une source principale et une question de recherche.

---

## 3. C4 niveau 2 — conteneurs, profil PFA

```mermaid
flowchart TB
    subgraph PFA["Profil PFA — Docker Compose"]
        WEB["Interface web<br/>React + Vite + TypeScript"]
        API["API<br/>FastAPI + Pydantic"]
        WK["Traitement par lots<br/>ordonnanceur interne"]
        DB[("PostgreSQL 16<br/>brut, analyses, agrégats")]
        VOL[("Volume d'artefacts<br/>modèles, rapports")]
    end

    YT["YouTube Data API"]
    HF["Modèles publics"]

    WEB -->|"JSON / HTTPS"| API
    API -->|"SQL"| DB
    API -->|"lecture"| VOL
    WK -->|"REST"| YT
    WK -->|"au démarrage"| HF
    WK -->|"écriture"| DB
    WK -->|"écriture"| VOL
```

Trois décisions déjà argumentées et maintenues : un seul moteur de base de données, une interface de modèle interchangeable, et des agrégats calculés à l'écriture.

---

## 4. C4 niveau 2 — conteneurs, profil Big Data

```mermaid
flowchart TB
    subgraph BD["Profil Big Data — environnement local"]
        ING["Ingestion<br/>routage et tampon"]
        LAKE[("Stockage historique<br/>fichiers tabulaires partitionnés")]
        QUAL["Portail de qualité<br/>contrôles bloquants"]
        ORCH["Orchestration<br/>traitements planifiés"]
        PROC["Traitement distribué<br/>agrégats et modèles"]
        REG["Registre de modèles<br/>versions et métriques"]
        VIZ["Restitution décisionnelle<br/>tableaux de bord"]
        SERV[("Base de service<br/>PostgreSQL")]
    end

    SRC["Sources<br/>YouTube, CSV, rejeu"]
    SRC --> ING
    ING --> LAKE
    LAKE --> QUAL
    QUAL --> PROC
    ORCH --> ING
    ORCH --> QUAL
    ORCH --> PROC
    PROC --> LAKE
    PROC --> REG
    LAKE --> VIZ
    REG --> VIZ
    PROC --> SERV
    SERV --> VIZ
```

**Le point de conception à retenir.** Le stockage historique et la base de service ne sont pas deux vérités concurrentes : le premier garde l'histoire, la seconde sert le produit. Une seule règle d'écriture : le pipeline écrit dans l'historique, puis projette dans la base de service. Jamais l'inverse.

---

## 5. Le socle commun : contrats

Ces contrats sont indépendants de la technologie. Ils sont la partie que les deux profils doivent respecter à l'identique.

| Contrat | Entrée | Sortie | Utilisé par |
| :-- | :-- | :-- | :-- |
| `Connector` | Événement, source, curseur | Flux de messages bruts, statut de lot | Les deux profils |
| `Normalizer` | Texte brut | Texte normalisé, script, langue | Les deux profils |
| `SentimentModel` | Liste de textes | Étiquettes, confiance, version | Les deux profils |
| `TopicExtractor` | Texte normalisé | Thèmes, mots-clés, score | Les deux profils |
| `Aggregator` | Analyses et horodatages | Fenêtres : volume, polarité, anomalie | Les deux profils |
| `Serving` | Événement, filtre | Volume, polarité, sujets, entités | Les deux profils |
| `QualityGate` | Lot | Accepté, rejeté, rapport de contrôle | Les deux profils |
| `ModelRegistry` | Modèle entraîné, métriques | Version, métriques, jeu de données | Les deux profils |

**Ce que le socle commun interdit.** Aucun composant du profil Big Data ne définit son propre vocabulaire de sentiment, de sujet ou de fenêtre. S'il le fait, la restitution décisionnelle et le tableau de bord produit racontent deux histoires différentes, et plus personne ne peut dire laquelle est vraie.

---

## 6. Où chaque technologie se situe, et ce qu'elle sert dans Mioevents

Le CDC du module Big Data est arrivé le 03/12/2026. Il **impose** la chaîne : Kafka Connect, Debezium ou NiFi pour l'ingestion ; Delta Lake ou Iceberg pour le stockage ; Great Expectations pour la qualité ; Spark SQL pour le cube ; Spark MLlib pour le modèle ; Airflow pour l'orchestration ; MLflow pour le suivi ; Superset et Grafana pour la restitution ; un catalogue, la sécurité et le RGPD pour la gouvernance.

La question n'est donc plus « pourquoi ces outils ? », mais deux autres questions : **quelle variante** retenir dans chaque famille imposée, et **quel rôle précis** chaque brique joue dans Mioevents.

| Famille imposée par le CDC | Variante à trancher | Rôle dans Mioevents | Couche | Décision |
| :-- | :-- | :-- | :-- | :-- |
| Ingestion en flux | Kafka Connect, Debezium ou NiFi | Router les sources et capturer les changements de la base de service | Ingestion | DEC-057 |
| Capture de changements | Debezium sur la base de service | Fournir une source en CDC, comme demandé par le CDC §2 ; Debezium est le choix retenu, avec repli « boîte d'envoi » | Ingestion | DEC-054 (tranchée) |
| Stockage lakehouse | Delta Lake ou Iceberg | Conserver l'historique en trois couches | Bronze, Silver, Gold | DEC-056 |
| Qualité | Great Expectations | Bloquer un lot non conforme avant l'entrée en Silver | Silver | Imposé, sans variante |
| Cube analytique | Spark SQL | Construire le cube et les features de fenêtre | Gold | Imposé, sans variante |
| Modèle | Spark MLlib | Entraîner et évaluer un modèle de sentiment avec feature engineering | Gold → modèle | Imposé, sans variante |
| Orchestration | Airflow | Planifier, reprendre et tracer toute la chaîne | Transverse | Imposé, sans variante |
| Suivi d'expériences | MLflow | Tracer paramètres, métriques et artefacts | Transverse | Imposé, sans variante |
| Restitution métier | Superset | Trois indicateurs décisionnels, alimentés depuis Gold | Gold → restitution | Imposé, sans variante |
| Monitoring | Grafana | Latence, fraîcheur et volume par lot | Transverse | Imposé, sans variante |
| Catalogue de métadonnées | À trancher | Décrire les tables Gold : propriétaire, lignage, fraîcheur | Gouvernance | DEC-055 |

**Ce que ce tableau ne dit plus.** Il ne dit plus « candidat » ni « ouverte » pour les briques imposées. Une brique imposée par le CDC n'est pas un choix : le choix porte sur la variante, pas sur l'existence.

### 6.1 Ce qui est refusé, et pourquoi

| Technologie | Pourquoi elle est refusée dans le MVP |
| :-- | :-- |
| Microservices | Trois services pour un parcours mono-événement ajoutent du réseau, du déploiement et des pannes sans améliorer la mesure |
| Kubernetes | Un cluster pour une démonstration sur une machine : sans objet |
| Stockage vectoriel | Aucun besoin de recherche sémantique dans le MVP |
| Orchestrateur de traitements dans le MVP | L'ordonnanceur interne suffit pour quelques collectes planifiées |
| Entrepôt de données dans le MVP | Une base relationnelle couvre les agrégats d'un match |

### 6.2 Ce qui est refusé dans les deux profils

| Élément | Raison |
| :-- | :-- |
| Comptes multi-utilisateurs et fédération d'identité | Hors périmètre, mono-utilisateur avec clé |
| Publication automatique vers les plateformes | Aucune fonction d'écriture externe |
| Haute disponibilité et réplication | Sans objet pour un projet académique |
| Traitement de données privées | Interdit par les conditions et par la loi 09-08 |

### 6.3 La décision Lambda, et son risque

Le CDC impose de choisir **Lambda ou Kappa**, et de justifier. Nous proposons **Lambda**, pour quatre raisons développées dans `07_BIGDATA_PROPOSAL.md` §2.3 : le passé n'est pas dans un journal, le quota interdit de rejouer l'historique depuis la source, le cas métier a bien deux dimensions, et la réconciliation est démontrable.

| Risque de Lambda | Ce qu'il produit | Réponse retenue |
| :-- | :-- | :-- |
| Duplication de la logique métier | Deux codes qui divergent | Une seule bibliothèque de transformation, appelée par les deux chemins |
| Divergence des agrégats | Deux vérités dans Gold | Test de réconciliation sur trois fenêtres, dont une avec un pic ; publication bloquée si l'écart n'est pas expliqué |
| Complexité d'exploitation | Deux chemins à maintenir | Un seul DAG Airflow couvre les deux chemins, avec un statut par exécution |

**Ce qu'un choix Kappa aurait exigé.** Un journal de flux couvrant tout l'historique. Or les commentaires des matchs déjà joués n'ont jamais transité par notre flux : ils ont été collectés par interrogation et stockés en fichiers. Un journal ne rejoue pas ce qui n'y est jamais entré : Kappa seul laisserait donc l'historique hors du dispositif, ce qui contredit la dimension batch exigée par le CDC §2.

---

## 7. Traçabilité exigence → composant

| Exigence | Composant porteur | Profil |
| :-- | :-- | :-- |
| REQ-F-01 à F-04 | API, base de service | PFA |
| REQ-F-05, F-06, F-07 | `Connector` (CSV, YouTube) | Les deux |
| REQ-F-08 | Lot de collecte, journaux | Les deux |
| REQ-F-09 | Ordonnanceur interne (PFA), orchestrateur (Big Data) | Les deux |
| REQ-F-10, F-11, F-12 | `Normalizer` | Les deux |
| REQ-F-13 à F-16 | `SentimentModel` | Les deux |
| REQ-F-17 à F-19 | `TopicExtractor` | Les deux |
| REQ-F-20 à F-24 | `Aggregator`, alertes | Les deux |
| REQ-F-25 à F-29 | `Serving`, interface web | PFA |
| REQ-F-40 à F-47 | Agent et ses outils | PFA |
| REQ-BD-01 | Rapport de volumétrie | Big Data |
| REQ-BD-02 | `Connector` + lots rejouables | Big Data |
| REQ-BD-03 | Stockage historique | Big Data |
| REQ-BD-04 | `QualityGate` | Big Data |
| REQ-BD-05 | Orchestrateur | Big Data |
| REQ-BD-06 | Traitement distribué | Big Data |
| REQ-BD-07 | `ModelRegistry` | Big Data |
| REQ-BD-08 | Restitution décisionnelle | Big Data |
| REQ-BD-09 | Socle commun (§5) | Les deux |
| REQ-BD-15, BD-19, BD-24, BD-25 | Livrables, fiche de contribution, faisabilité locale, secrets | Les deux |

---

## 8. Déploiement

### 8.1 Profil PFA

```mermaid
flowchart LR
    NAV["Navigateur"] -->|"HTTP 8080"| NG["Interface web servie"]
    NG -->|"/api"| UV["API<br/>serveur applicatif"]
    UV --> PG[("PostgreSQL")]
    UV --> ART[("Volume : modèles et rapports")]
    WK["Traitement par lots"] --> PG
    WK --> ART
```

Démarrage attendu : une commande d'orchestration de conteneurs, avec la base et l'API, puis une commande de traitement par lots. Le mode développement remplace l'orchestration par deux processus locaux et une base conteneurisée.

### 8.2 Profil Big Data

Le profil Big Data ajoute l'ingestion, le stockage historique, le portail de qualité, l'orchestrateur et la restitution. Il ne remplace pas le profil PFA : il s'exécute à côté, sur la même machine de démonstration, avec ses propres secrets et son propre espace de stockage.

**Faisabilité vérifiée à la date de ce document :**

| Prérequis | État mesuré |
| :-- | :-- |
| Docker | Version 29.9.3 présente |
| Java | Version 21 LTS présente |
| Python | Version 3.14.4 — **tranchée** le 03/12 : supportée par PySpark 4.3.0 (3.11 à 3.14) et par l'image Docker officielle |
| Traitement distribué local | **Absent** : aucun module de traitement distribué installé |
| Orchestrateur | **Absent** |
| Portail de qualité | **Absent** |
| Registre de modèles | **Absent** |
| Outils de restitution décisionnelle | **Absents** |

Autrement dit : l'infrastructure de base est là (conteneurs et Java), les briques applicatives ne le sont pas. C'est une bonne nouvelle pour la faisabilité, et une mauvaise pour le planning : chaque brique ajoutée doit être justifiée et installée, pas seulement citée.

---

## 9. Sécurité et secrets

| Sujet | Règle |
| :-- | :-- |
| Secrets | Variables d'environnement, jamais dans le dépôt ; un fichier d'exemple sans valeur |
| Séparation des profils | Aucune clé partagée entre profil PFA et profil Big Data |
| Écritures | Clé d'administration sur toutes les écritures, comparaison à temps constant |
| Lectures | Publiques sur le périmètre de démonstration, sans données personnelles |
| Réseau | Exposition locale uniquement ; aucune publication sur Internet |
| Données | Aucun texte brut versionné ; identifiants hachés ; purge à 90 jours |
| Journaux | Aucun secret, aucune donnée personnelle dans les journaux |

---

## 10. Risques de l'architecture commune

| # | Risque | Effet | Réponse |
| :-: | :-- | :-- | :-- |
| A1 | Deux profils divergent et racontent deux histoires | Plus de vérité unique | Socle commun obligatoire, contrats partagés, tests de conformité |
| A2 | Le profil Big Data n'est jamais exécuté | Architecture affirmée, non prouvée | Étape de faisabilité dédiée dans le planning (voir `08_ROADMAP.md`) |
| A3 | La technologie est choisie avant le besoin | Complexité inutile | Tableau §6 : un besoin par outil, sinon retrait |
| A4 | La base de service et l'historique divergent | Indicateurs incohérents | Une seule règle d'écriture : historique puis projection |
| A5 | Le profil Big Data absorbe tout le temps disponible | MVP L2 en retard | Le MVP reste prioritaire jusqu'au 17/12 |
| A6 | La démonstration dépend d'un service externe | Démonstration fragile | Rejeu et import CSV comme chemins de secours |

---

## 11. Ce qui est différé, et à quelle condition

| Sujet différé | Condition de réexamen |
| :-- | :-- |
| Flux permanent | Le délai de décision mesuré dépasse la fenêtre de traitement par lots |
| Orchestrateur externe | Plus de cinq traitements planifiés, ou besoin de reprise après panne |
| Stockage historique | Plus d'un match conservé, ou besoin de comparaison sur une saison |
| Portail de qualité | Plus de trois sources, ou plus de 5 % de lignes invalides observées |
| Registre de modèles | Plus de deux versions de modèle en production |
| Restitution décisionnelle | Un responsable décisionnel identifié avec un besoin daté |
| Recherche sémantique | Un besoin de recherche par similarité est formulé et mesuré |

Une ligne de ce tableau ne devient une décision qu'avec sa condition remplie. Sans la condition, elle reste une veille technologique, pas une architecture.

---

## 12. Décisions en attente d'approbation

| ID | Question | Qui valide |
| :-- | :-- | :-- |
| DEC-006 | Valider la séparation en deux profils d'exécution avec un socle commun | Encadrant et enseignant du module |
| DEC-010 | Confirmer Lambda comme choix, avec le risque de duplication et son test de réconciliation | **Tranchée par le binôme** : Lambda retenu (test de réconciliation), Kappa documenté comme repli | Enseignant du module |
| DEC-054 | Accepter la capture de changements sur la base de service comme source en CDC | **Tranchée par le binôme** : Debezium retenu, repli « boîte d'envoi » | Enseignant du module |
| DEC-055 | Trancher le catalogue de métadonnées (outil dédié ou registre versionné) | Enseignant du module |
| DEC-056 | Trancher le format du stockage historique (Delta ou Iceberg) | Enseignant du module |
| DEC-057 | Trancher la variante d'ingestion (Kafka Connect, Debezium seul ou NiFi) | Enseignant du module |
| DEC-052 | Binôme et répartition écrite des trois lots sur deux personnes | **Validée par l'enseignant le 03/12/2026** | Enseignant du module |
| DEC-031 | Trancher la version de Python (3.11, 3.12 ou 3.14) avant l'installation des dépendances | **Tranchée par le binôme** : 3.14.4 conservé, supporté par PySpark 4.3.0 | Encadrant et binôme |
| DEC-053 | Verser le CDC Big Data dans le dépôt pour le citer sans ambiguïté | Encadrant |

**Question ouverte à porter au responsable :** la séparation en deux profils est-elle acceptée comme réponse à la contradiction entre les deux cahiers des charges, ou l'enseignant du module Big Data attend-il une architecture unique ? C'est la question qui conditionne tout ce document : elle décide si les couches imposées restent confinées au profil Big Data ou doivent être installées aussi dans le parcours produit.
