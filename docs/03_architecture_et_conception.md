# Architecture et conception — v1.0

**Projet :** Plateforme de Social Listening et d'analyse de sentiments pour les événements de football
**Étudiants :** Ihssane Moutchou, Aymen Ichqarrane — **Encadrant :** Larhlimi Abderrahim — **Établissement :** EMSI
**Date :** 27/11/2026 — **Jalon :** Semaine 3 — Architecture et conception
**Critère de validation visé :** architecture validée (C4 + UML + modèle de données + décisions).

---

## 1. Drivers d'architecture

L'architecture est guidée par six attributs de qualité, hiérarchisés :

| Priorité | Attribut | Exigence source | Traduction architecturale |
| --: | :-- | :-- | :-- |
| 1 | **Traçabilité / reproductibilité** | NF10, O7 | Chaque étape du pipeline est une fonction pure et versionnée ; brut et normalisé coexistent ; graines et splits figés |
| 2 | **Modularité du NLP** | F4.3, R3 | Le classifieur est derrière une interface (`SentimentModel`) : baseline et transformers interchangeables sans toucher l'API |
| 3 | **Découplage collecte / analyse** | F2.4, R1 | Connecteurs derrière une interface ; import CSV de première classe ; aucun couplage API dans le chemin de démonstration |
| 4 | **Performance de lecture** | NF2 | Agrégats précalculés par fenêtre, index composites, cache Redis optionnel |
| 5 | **Sécurité et vie privée** | NF5–NF9 | Secrets par environnement, écriture protégée, auteurs hachés, purge planifiée |
| 6 | **Simplicité opérationnelle** | NF13, contrainte 10 semaines | Un seul moteur de base de données, Docker Compose, pas de broker ni de Kubernetes |

**Ce que l'architecture refuse explicitement :** microservices, Kafka, Kubernetes, data lake, stockage vectoriel. Chacun ajouterait des semaines d'ingénierie sans servir l'évaluation du modèle, qui est le cœur du barème.

---

## 2. C4 niveau 1 — Contexte

```mermaid
C4Context
    title Diagramme de contexte — plateforme d'analyse de sentiments football

    Person(cm, "Community manager", "Suit le climat d'un match et prépare la réaction")
    Person(journaliste, "Journaliste sportif", "Identifie le fait de match le plus commenté")
    Person(analyste, "Analyste fédération", "Compare les matchs et suit les joueurs exposés")

    System(plateforme, "Plateforme Social Listening Football", "Collecte, normalise, prédit le sentiment, extrait les sujets, détecte les pics et restitue un dashboard")

    System_Ext(youtube, "YouTube Data API v3", "Commentaires et live chat publics")
    System_Ext(x_api, "X API", "Publications récentes — optionnel, payant")
    System_Ext(hf, "Hugging Face Hub", "Modèles pré-entraînés et datasets publics")
    System_Ext(labelstudio, "Label Studio", "Annotation du corpus football, hors ligne")
    System_Ext(csv, "Fichiers CSV / chronologies", "Import manuel autorisé")

    Rel(cm, plateforme, "Consulte le dashboard, filtre par sujet et période", "HTTPS")
    Rel(journaliste, plateforme, "Explore les pics, exporte les agrégats", "HTTPS")
    Rel(analyste, plateforme, "Compare les événements, consulte les classements", "HTTPS")

    Rel(plateforme, youtube, "Récupère les commentaires publics", "REST / quota")
    Rel(plateforme, x_api, "Récupère les posts récents si accès disponible", "REST / payant")
    Rel(plateforme, hf, "Télécharge les poids et tokenizers", "HTTPS")
    Rel(labelstudio, plateforme, "Exporte le corpus annoté", "JSON/CSV")
    Rel(csv, plateforme, "Alimente un événement hors ligne", "Import")
```

**Frontières.** La plateforme ne publie rien sur les réseaux : elle lit, analyse et restitue. Aucun message n'est envoyé automatiquement à un tiers — les alertes sont consultables dans le dashboard (F6.5), ce qui évite toute action irréversible et tout risque de spam.

---

## 3. C4 niveau 2 — Conteneurs

```mermaid
C4Container
    title Diagramme de conteneurs — MVP mono-événement

    Person(user, "Utilisateur métier", "Community manager / journaliste / analyste")

    System_Boundary(sb, "Plateforme Social Listening Football") {
        Container(web, "Dashboard web", "React 18, Vite, TypeScript, Recharts", "Visualisations, filtres, export CSV")
        Container(api, "API REST", "FastAPI, Pydantic v2, SQLAlchemy 2.0", "Endpoints de lecture et d'administration, OpenAPI")
        Container(worker, "Worker d'ingestion et d'analyse", "Python, APScheduler, Transformers", "Collecte planifiée, prétraitement, prédiction, agrégats, alertes")
        ContainerDb(db, "Base de données", "PostgreSQL 16", "Commentaires bruts (JSONB), analyse, agrégats, alertes")
        ContainerDb(fs, "Stockage d'artefacts", "Volume local monté", "Poids des modèles, rapports JSON, figures")
    }

    System_Ext(youtube, "YouTube Data API v3", "Commentaires publics")
    System_Ext(hf, "Hugging Face Hub", "Modèles pré-entraînés")

    Rel(user, web, "Utilise", "HTTPS")
    Rel(web, api, "Appelle", "JSON / HTTPS")
    Rel(api, db, "Lit et écrit", "SQL / TCP")
    Rel(api, fs, "Sert les rapports", "Lecture disque")
    Rel(worker, youtube, "Collecte", "REST")
    Rel(worker, hf, "Charge le modèle", "HTTPS au démarrage")
    Rel(worker, db, "Écrit analyses et agrégats", "SQL")
    Rel(worker, fs, "Écrit métriques et figures", "Écriture disque")
```

**Choix structurant.** Le worker et l'API sont deux processus du **même** code applicatif : ils partagent `domain/`, `storage/` et `nlp/`. Ce n'est pas une architecture distribuée, c'est une séparation d'exécution (requêtes synchrones vs traitements longs), ce qui évite qu'une collecte de 5 000 commentaires bloque une requête HTTP.

---

## 4. C4 niveau 3 — Composants

### 4.1 API

```mermaid
flowchart LR
    subgraph API["api/ — FastAPI"]
        R1["routers/events.py"]
        R2["routers/analytics.py"]
        R3["routers/admin.py"]
        R4["routers/health.py"]
        D1["deps.py — auth clé, session DB"]
        S1["schemas/ — Pydantic"]
        E1["errors.py — gestion uniforme"]
    end
    R1 --> D1
    R2 --> D1
    R3 --> D1
    R1 --> S1
    R2 --> S1
    R1 --> REPO["storage/repositories.py"]
    R2 --> REPO
    R3 --> JOBS["streaming/scheduler.py"]
    REPO --> DB[("PostgreSQL")]
    JOBS --> DB
    E1 -.-> R1
    E1 -.-> R2
```

| Composant | Responsabilité | Ne fait pas |
| :-- | :-- | :-- |
| `routers/events.py` | CRUD événement, entités, sources | Aucun calcul NLP |
| `routers/analytics.py` | Agrégats, séries temporelles, sujets, alertes, commentaires | Aucune écriture de collecte |
| `routers/admin.py` | Déclenchement d'un job, réentraînement, purge | Aucun accès direct au modèle en mémoire |
| `deps.py` | Injection de session, vérification de clé, pagination | Logique métier |
| `storage/repositories.py` | Toutes les requêtes SQL, une fonction par cas d'usage | Aucun SQL dans les routers |

### 4.2 Pipeline NLP

```mermaid
flowchart TD
    A["Connecteur<br/>CSV / YouTube / Replay"] --> B["Normalisation<br/>URL, mentions, emojis, arabizi, espaces"]
    B --> C["Détection langue et script<br/>ar / fr / en / mixed"]
    C --> D["SentimentModel.predict<br/>baseline ou transformer"]
    D --> E["Extraction de sujets<br/>lexique football + TF-IDF"]
    E --> F["Persistance<br/>comment_analysis + comment_topics"]
    F --> G["Agrégation par fenêtre<br/>volume, polarité, top sujets"]
    G --> H["Détection de pics<br/>z robuste / CUSUM"]
    H --> I["Alerte<br/>fenêtre + sujets + extraits"]
```

| Étape | Entrée | Sortie | Mode d'échec | Traitement |
| :-- | :-- | :-- | :-- | :-- |
| Connecteur | Événement + source | Lots de messages bruts | Quota, 403, réseau | Job `failed`, reprise idempotente |
| Normalisation | `text_raw` | `text_normalized` | Texte vide après nettoyage | Message conservé, marqué `empty_after_clean`, exclu des métriques |
| Langue | Texte normalisé | `lang`, `script` | Ambiguïté | Valeur `mixed` par défaut, jamais bloquant |
| Sentiment | Texte + langue | Label + score | Modèle indisponible | Repli sur baseline ; job marqué `degraded` |
| Sujets | Texte + lexique | Thèmes + mots-clés | Aucun thème trouvé | Thème `autre` (explicite, pas vide) |
| Agrégation | Analyses + temps | Fenêtres 2 min | Trou temporel | Fenêtre à 0, pas d'interpolation |
| Pics | Série de volumes | Fenêtres anormales | Série trop courte (< 10 fenêtres) | Aucune alerte, mention dans les logs |

**Règle d'or :** aucune étape ne lève d'exception non gérée sur une donnée individuelle. Un message malformé est journalisé, marqué, et le lot continue. Un lot entièrement invalide fait échouer le job, jamais le service.

---

## 5. UML — Cas d'usage

```mermaid
flowchart LR
    CM(["Community manager"])
    JR(["Journaliste"])
    AN(["Analyste"])
    AD(["Administrateur"])

    subgraph SYS["Plateforme"]
        UC1["Créer un événement"]
        UC2["Importer ou collecter des commentaires"]
        UC3["Analyser le sentiment"]
        UC4["Explorer les sujets et mots-clés"]
        UC5["Détecter et consulter les pics"]
        UC6["Filtrer et comparer les périodes"]
        UC7["Exporter les agrégats"]
        UC8["Déclencher un job ou une purge"]
        UC9["Consulter les métriques du modèle"]
    end

    CM --> UC1
    CM --> UC5
    CM --> UC3
    JR --> UC4
    JR --> UC5
    JR --> UC7
    AN --> UC6
    AN --> UC7
    AD --> UC8
    AD --> UC9
    UC2 -.->|include| UC3
    UC1 -.->|include| UC2
```

---

## 6. UML — Diagramme de classes (domaine)

```mermaid
classDiagram
    class Event {
        +UUID id
        +str name
        +date starts_at
        +date ends_at
        +str competition
        +EventStatus status
        +archive()
    }

    class Team {
        +UUID id
        +str name
        +str country
    }

    class Player {
        +UUID id
        +str name
        +str position
    }

    class Entity {
        +UUID id
        +str label
        +EntityType type
        +list aliases
    }

    class Source {
        +UUID id
        +SourceKind kind
        +str external_ref
        +bool enabled
    }

    class CollectionJob {
        +UUID id
        +JobStatus status
        +datetime started_at
        +int items_ingested
        +str error
        +run()
        +retry()
    }

    class Comment {
        +UUID id
        +str external_id
        +str content_hash
        +str text_raw
        +str text_normalized
        +str author_hash
        +str lang
        +str script
        +datetime published_at
    }

    class CommentAnalysis {
        +UUID id
        +SentimentLabel sentiment
        +float confidence
        +str model_version
        +datetime analyzed_at
    }

    class Topic {
        +UUID id
        +str code
        +str label
        +list keywords
    }

    class TrendWindow {
        +UUID id
        +datetime window_start
        +int volume
        +float negative_ratio
        +float anomaly_score
    }

    class Alert {
        +UUID id
        +AlertLevel level
        +str reason
        +bool acknowledged
    }

    class SentimentModel {
        <<interface>>
        +predict(texts) list
        +version() str
    }

    class BaselineModel {
        +predict(texts) list
    }

    class TransformerModel {
        +str model_name
        +predict(texts) list
    }

    Event "1" --> "*" Comment : regroupe
    Event "1" --> "*" Source : configure
    Event "1" --> "*" Entity : définit
    Event "*" --> "2" Team : oppose
    Team "1" --> "*" Player : compose
    Source "1" --> "*" CollectionJob : déclenche
    CollectionJob "1" --> "*" Comment : ingère
    Comment "1" --> "1" CommentAnalysis : reçoit
    Comment "*" --> "*" Topic : aborde
    Event "1" --> "*" TrendWindow : agrège
    TrendWindow "1" --> "*" Alert : déclenche
    SentimentModel <|.. BaselineModel
    SentimentModel <|.. TransformerModel
```

**Point de conception clé.** `SentimentModel` est une interface (protocole Python). L'API et le worker ne connaissent que `predict(texts) -> list[Prediction]` et `version()`. Changer de modèle ne modifie ni le schéma de base (seulement `model_version`), ni l'API, ni le dashboard.

---

## 7. UML — Séquences

### 7.1 Collecte et analyse d'un lot

```mermaid
sequenceDiagram
    autonumber
    actor Admin
    participant API as API FastAPI
    participant Sched as Scheduler
    participant Conn as Connecteur
    participant Norm as Normalisation
    participant Model as SentimentModel
    participant DB as PostgreSQL

    Admin->>API: POST /events/{id}/collect
    API->>Sched: créer un CollectionJob
    Sched->>DB: job status = pending
    Sched->>Conn: fetch(event, source, cursor)
    Conn-->>Sched: messages bruts
    Sched->>Norm: normalize(messages)
    Norm-->>Sched: textes normalisés + langue
    Sched->>Model: predict(texts)
    Model-->>Sched: labels + scores
    Sched->>DB: upsert comments (content_hash)
    Sched->>DB: insert comment_analysis
    Sched->>DB: recalcul fenêtres + alertes
    Sched->>DB: job status = succeeded, items_ingested
    API-->>Admin: 202 Accepted + job_id
```

**Idempotence.** Le `upsert` s'appuie sur `content_hash` (SHA-256 du texte normalisé + source). Rejouer un lot ne crée aucun doublon : l'opération est rejouable sans effet de bord, condition indispensable pour un connecteur qui échoue au milieu d'une pagination.

### 7.2 Consultation du dashboard

```mermaid
sequenceDiagram
    autonumber
    actor CM as Community manager
    participant Web as Dashboard React
    participant API as API FastAPI
    participant DB as PostgreSQL

    CM->>Web: ouvre l'événement, filtre Arbitrage + 60-90 min
    Web->>API: GET /events/{id}/metrics?topic=arbitrage&from=...&to=...
    API->>DB: SELECT agrégats précalculés
    DB-->>API: volumes, polarité, top sujets
    API-->>Web: 200 JSON
    Web-->>CM: graphiques + classements
    CM->>Web: clique sur un pic
    Web->>API: GET /events/{id}/comments?window=...
    API->>DB: SELECT commentaires de la fenêtre
    API-->>Web: 200 JSON paginé
```

**Performance.** Les lectures ne recalculent jamais le NLP : elles lisent `trend_windows` et `comment_analysis`. C'est ce qui garantit NF2 (p95 < 500 ms) même avec 50 000 commentaires.

### 7.3 Cycle d'annotation et d'entraînement (hors ligne)

```mermaid
sequenceDiagram
    autonumber
    actor Annot as Annotateurs
    participant LS as Label Studio
    participant Script as scripts/train.py
    participant HF as Hugging Face
    participant Repo as reports/

    Annot->>LS: annotent 1 200 commentaires
    LS-->>Script: export JSON
    Script->>Script: validation, déduplication, split par événement
    Script->>HF: chargement du modèle pré-entraîné
    Script->>Script: fine-tuning, 3 graines
    Script->>Repo: metrics.json + matrice de confusion + erreurs
    Script-->>Annot: rapport de κ et de désaccords
```

---

## 8. UML — Diagrammes d'états

### 8.1 Cycle de vie d'un job de collecte

```mermaid
stateDiagram-v2
    [*] --> pending
    pending --> running : worker démarre
    running --> succeeded : lot traité
    running --> degraded : modèle de repli utilisé
    running --> failed : erreur API ou base
    failed --> running : retry manuel
    degraded --> succeeded : reprise nominale
    succeeded --> [*]
    failed --> abandoned : 3 échecs consécutifs
    abandoned --> [*]
```

### 8.2 Cycle de vie d'une alerte

```mermaid
stateDiagram-v2
    [*] --> candidate
    candidate --> confirmed : score > seuil et volume minimal
    candidate --> dismissed : score retombe
    confirmed --> acknowledged : prise en compte par l'utilisateur
    acknowledged --> archived : fin de l'événement
    confirmed --> archived : expiration
    dismissed --> [*]
    archived --> [*]
```

**Justification du double état.** Une alerte « candidate » permet de journaliser les faux positifs sans polluer l'interface : c'est une exigence de mesure du taux de fausses alertes (F6.2), pas un détail d'implémentation.

---

## 9. UML — Déploiement

```mermaid
flowchart TB
    subgraph Poste["Machine de démonstration (Docker Desktop)"]
        subgraph FE["conteneur frontend"]
            N["Nginx + build React"]
        end
        subgraph BE["conteneur api"]
            U["Uvicorn / FastAPI"]
        end
        subgraph WK["conteneur worker"]
            P["Python + APScheduler"]
        end
        subgraph DATA["conteneur db"]
            PG[("PostgreSQL 16 + volume")]
        end
        subgraph CACHE["conteneur redis (optionnel)"]
            RD[("Cache agrégats")]
        end
        VOL[("Volume artefacts : modèles, rapports")]
    end
    NAV["Navigateur de l'utilisateur"] -->|"HTTP 8080"| N
    N -->|"proxy /api"| U
    U --> PG
    U -.-> RD
    P --> PG
    P --> VOL
    U --> VOL
```

Le mode « développement » remplace Compose par deux processus locaux (`uvicorn --reload`, `npm run dev`) et une base Docker unique.

---

## 10. Modèle de données

### 10.1 Diagramme entité-association

```mermaid
erDiagram
    EVENTS ||--o{ SOURCES : configure
    EVENTS ||--o{ EVENT_ENTITIES : reference
    EVENTS ||--o{ COMMENTS : regroupe
    EVENTS ||--o{ TREND_WINDOWS : agrege
    SOURCES ||--o{ COLLECTION_JOBS : declenche
    COLLECTION_JOBS ||--o{ COMMENTS : ingere
    COMMENTS ||--|| COMMENT_ANALYSIS : analyse
    COMMENTS ||--o{ COMMENT_TOPICS : aborde
    TOPICS ||--o{ COMMENT_TOPICS : classe
    TREND_WINDOWS ||--o{ ALERTS : provoque

    EVENTS {
        uuid id PK
        text name
        timestamptz starts_at
        timestamptz ends_at
        text competition
        text status
    }
    COMMENTS {
        uuid id PK
        uuid event_id FK
        uuid source_id FK
        text external_id
        char64 content_hash UK
        text text_raw
        text text_normalized
        char64 author_hash
        text lang
        text script
        timestamptz published_at
        timestamptz collected_at
    }
    COMMENT_ANALYSIS {
        uuid id PK
        uuid comment_id FK
        text sentiment
        numeric confidence
        text model_version
    }
    TREND_WINDOWS {
        uuid id PK
        uuid event_id FK
        timestamptz window_start
        int volume
        numeric negative_ratio
        numeric anomaly_score
    }
    ALERTS {
        uuid id PK
        uuid window_id FK
        text level
        text reason
        boolean acknowledged
    }
```

### 10.2 Tables et règles

| Table | Rôle | Colonnes clés | Index |
| :-- | :-- | :-- | :-- |
| `events` | Un match | `id`, `starts_at`, `ends_at`, `status` | `(starts_at)` |
| `teams`, `players` | Référentiel | `id`, `name` | `(lower(name))` |
| `event_entities` | Entités suivies (joueur, équipe, hashtag, alias) | `event_id`, `type`, `label`, `aliases[]` | `(event_id, type)` |
| `sources` | Configuration de collecte | `event_id`, `kind`, `external_ref`, `enabled` | `(event_id)` |
| `collection_jobs` | Traçabilité d'exécution | `status`, `started_at`, `items_ingested`, `error` | `(status, started_at)` |
| `comments` | Message brut + normalisé | `content_hash` **UNIQUE**, `published_at`, `author_hash` | `(event_id, published_at)`, `(event_id, lang)` |
| `comment_analysis` | Prédiction | `comment_id`, `sentiment`, `confidence`, `model_version` | `(sentiment)`, `(comment_id)` |
| `topics` | Thèmes football | `code`, `label`, `keywords[]` | `(code)` UNIQUE |
| `comment_topics` | Association N-N | `comment_id`, `topic_id`, `score` | `(topic_id, score)` |
| `trend_windows` | Agrégat 2 minutes | `window_start`, `volume`, `negative_ratio`, `anomaly_score` | `(event_id, window_start)` UNIQUE |
| `alerts` | Pic confirmé | `window_id`, `level`, `acknowledged` | `(acknowledged, created_at)` |
| `dataset_manifests` | Traçabilité des corpus | `name`, `version`, `license`, `sha256`, `rows`, `kappa` | `(name, version)` |

**Choix JSONB.** `comments.raw_payload` (JSONB) conserve la réponse d'API d'origine sans créer 30 colonnes : utile pour l'audit et pour rejouer un prétraitement. Les colonnes utilisées en filtre ou en jointure restent typées et indexées — pas de « tout en JSON ».

**Rétention et minimisation.** `author_hash` remplace tout identifiant d'auteur ; les commentaires bruts sont purgés à 90 jours (`DELETE` planifié), les agrégats de `trend_windows` sont conservés. Une procédure de purge par événement existe (F8.3).

---

## 11. Contrats d'API

Base : `/api/v1`. Format : JSON. Erreurs : `{"code": "...", "message": "...", "details": {...}}` avec code HTTP approprié. Pagination : `?limit=50&cursor=...` renvoyant `next_cursor`.

| Méthode | Chemin | Rôle | Auth |
| :-- | :-- | :-- | :-- |
| `GET` | `/health` | Vivacité + version | Non |
| `GET` | `/events` | Liste des événements | Non |
| `POST` | `/events` | Créer un événement | Clé admin |
| `GET` | `/events/{id}` | Détail + entités + sources | Non |
| `PATCH` | `/events/{id}` | Modifier | Clé admin |
| `DELETE` | `/events/{id}` | Archiver (logique) | Clé admin |
| `POST` | `/events/{id}/entities` | Ajouter joueur/équipe/hashtag | Clé admin |
| `POST` | `/events/{id}/sources` | Configurer une source | Clé admin |
| `POST` | `/events/{id}/collect` | Déclencher un job | Clé admin |
| `POST` | `/events/{id}/import` | Importer un CSV | Clé admin |
| `GET` | `/events/{id}/metrics` | Volume, polarité, filtres | Non |
| `GET` | `/events/{id}/timeseries` | Série par fenêtre (`window=2m`) | Non |
| `GET` | `/events/{id}/topics` | Thèmes + volumes + polarité | Non |
| `GET` | `/events/{id}/keywords` | Top mots-clés | Non |
| `GET` | `/events/{id}/entities/ranking` | Classement joueurs/équipes | Non |
| `GET` | `/events/{id}/alerts` | Pics confirmés | Non |
| `GET` | `/events/{id}/comments` | Commentaires filtrables et paginés | Non |
| `GET` | `/events/{id}/export.csv` | Agrégats exportables | Non |
| `POST` | `/nlp/analyze` | Analyse à la volée (≤ 100 textes) | Clé admin |
| `GET` | `/admin/models` | Versions et métriques disponibles | Clé admin |
| `POST` | `/admin/purge` | Purge par date ou événement | Clé admin |

**Exemple de réponse — `GET /events/{id}/metrics`**

```json
{
  "event_id": "b1f0…",
  "window": {"from": "2026-11-21T19:00:00Z", "to": "2026-11-21T21:00:00Z"},
  "volume": {"total": 18432, "with_analysis": 18430},
  "sentiment": {"positive": 0.31, "negative": 0.44, "neutral": 0.25},
  "topics": [
    {"code": "arbitrage", "label": "Arbitrage", "volume": 5120, "negative_ratio": 0.68},
    {"code": "var", "label": "VAR", "volume": 2870, "negative_ratio": 0.61}
  ],
  "languages": {"ar": 0.52, "latin_mixed": 0.33, "fr": 0.11, "en": 0.04},
  "model_version": "darijabert-mix-v1",
  "generated_at": "2026-11-21T21:03:12Z"
}
```

**Décisions de contrat.** Les pourcentages sont des fractions `[0,1]` (pas des entiers) ; `model_version` est toujours présent (sinon les chiffres ne sont pas interprétables) ; les agrégats sont recalculés à l'écriture, jamais à la lecture.

---

## 12. Décisions d'architecture (ADR)

### ADR-001 — Choix du corpus
Voir `02_etat_de_lart_et_sources.md` §4 : AfriSenti `ary` + corpus football maison, UMSAB pour le multilingue.

### ADR-002 — PostgreSQL plutôt que MongoDB

| | |
| :-- | :-- |
| **Statut** | Accepté |
| **Contexte** | Le sujet laisse le choix. Les besoins réels : agrégations temporelles (fenêtres de 2 min), jointures sur entités et thèmes, intégrité des associations N-N, requêtes de filtrage multi-critères, et conservation d'un payload brut hétérogène. |
| **Décision** | PostgreSQL 16. Colonnes typées pour tout ce qui est filtré ou joint ; `JSONB` pour le payload brut. |
| **Justification** | Les agrégats temporels (`date_trunc`, `generate_series`, `window functions`) sont natifs et indexables ; les contraintes d'unicité (`content_hash`) garantissent l'idempotence au niveau base, ce que MongoDB n'offre pas aussi simplement ; un seul moteur à administrer pour un projet de 10 semaines. `JSONB` couvre le besoin de souplesse qui motivait MongoDB. |
| **Conséquences** | Migrations versionnées (Alembic) ; schéma à faire évoluer explicitement — c'est un coût accepté, et un gage de rigueur. |

### ADR-003 — API FastAPI + SQLAlchemy 2.0 + Pydantic v2

| | |
| :-- | :-- |
| **Statut** | Accepté |
| **Décision** | FastAPI avec SQLAlchemy 2.0 (mode async pour les lectures), Pydantic v2 pour les schémas, OpenAPI généré. |
| **Justification** | Validation d'entrée gratuite et stricte (NF7), documentation auto (utile en soutenance), typage partagé avec le pipeline. |
| **Conséquences** | Un modèle Pydantic par contrat d'API, généré depuis `domain/` pour éviter la duplication. |

### ADR-004 — Modèle NLP interchangeable derrière une interface

| | |
| :-- | :-- |
| **Statut** | Accepté |
| **Contexte** | Le modèle final n'est pas connu à la S3 ; la baseline doit exister dès la S5. |
| **Décision** | Protocole `SentimentModel` avec `predict(texts) -> list[Prediction]` et `version()`. Implémentations : `BaselineModel` (TF-IDF + LR), `TransformerModel` (DarijaBERT-mix, MARBERTv2, XLM-R). |
| **Justification** | Permet de mesurer une baseline tôt, de changer de modèle sans toucher l'API, et de comparer plusieurs modèles sur le même test (O2, O3). |
| **Conséquences** | `model_version` est stocké à chaque prédiction ; aucune prédiction n'est anonyme. |

### ADR-005 — Collecte par lots planifiés, pas en streaming

| | |
| :-- | :-- |
| **Statut** | Accepté |
| **Décision** | Polling planifié (APScheduler) par lots de N messages, cible de fraîcheur ≤ 60 s. Pas de WebSocket, pas de broker. |
| **Justification** | Les quotas YouTube (10 000 unités/jour, `liveChatMessages.list` à 5 unités) rendent un flux permanent coûteux et fragile ; la valeur métier (détecter un pic en 2 minutes de fenêtre) n'exige pas la seconde. |
| **Conséquences** | Le « temps réel » est un quasi-temps réel assumé et documenté ; le connecteur `ReplayConnector` rejoue un match avec des horodatages accélérés pour la démonstration. |

### ADR-006 — Frontend React + Vite + TypeScript + Recharts

| | |
| :-- | :-- |
| **Statut** | Accepté |
| **Décision** | SPA React, Vite, TypeScript, Recharts pour les séries, tableau HTML natif pour les classements. |
| **Justification** | Stack imposée (React) ; Vite pour la vitesse de développement ; TypeScript pour sécuriser les contrats d'API ; Recharts suffit (pas de besoin de D3 bas niveau). |
| **Conséquences** | Pas de SSR : inutile pour un outil interne authentifié par clé. |

### ADR-007 — Déploiement Docker Compose

| | |
| :-- | :-- |
| **Statut** | Accepté |
| **Décision** | `docker compose up` : frontend, api, worker, db, redis optionnel. Pas de Kubernetes, pas de cloud. |
| **Justification** | NF13 et reproductibilité (O7) : une commande, un environnement identique chez les deux étudiants et chez le jury. |
| **Conséquences** | Les modèles ne sont pas dans l'image : volume monté, téléchargés au premier démarrage (documenté dans le README). |

---

## 13. Traçabilité exigences → composants → vérification

| Exigence | Composant porteur | Preuve de vérification |
| :-- | :-- | :-- |
| F1.1–F1.3 | `routers/events.py`, `events` | Tests d'API CRUD + validation 422 |
| F2.1–F2.4 | `ingestion/`, `collection_jobs` | Test d'import 500 lignes, test de réimport (0 doublon), test de panne simulée |
| F2.5 | `streaming/scheduler.py` | Test de planification courte (10 min) |
| F3.1–F3.4 | `preprocessing/` | Jeu de 20 cas limites, test de conservation du brut |
| F4.1–F4.4 | `nlp/`, `SentimentModel` | Test d'inférence sur 100 textes, rapport de métriques |
| F5.1–F5.3 | `nlp/topics.py`, `comment_topics` | Vérification manuelle sur 50 commentaires par match |
| F6.1–F6.5 | `alerts/`, `trend_windows` | Test d'injection de pics, mesure rappel/précision |
| F7.1–F7.5 | `frontend/`, `routers/analytics.py` | Parcours manuel documenté + test de contrat JSON |
| F8.1–F8.3 | `routers/admin.py`, `scripts/` | Test de purge, test de réentraînement |
| NF1–NF3 | worker, index, agrégats | Chronométrage, test de charge |
| NF5–NF9 | `core/config.py`, `deps.py` | `git grep` secrets, test 401/403, revue de schéma |
| NF10–NF11 | `pyproject.toml`, `tests/`, graines | CI + deux exécutions comparées |

---

## 14. Sécurité et vie privée (analyse de menaces simplifiée)

| Menace | Scénario | Contre-mesure |
| :-- | :-- | :-- |
| **Fuite de secret** | Clé YouTube commitée | `.env` ignoré, `.env.example` sans valeur, contrôle `git grep` en CI |
| **Écriture non autorisée** | Un tiers déclenche une collecte ou une purge | Clé d'administration (`X-API-Key`) sur toutes les écritures, comparaison à temps constant |
| **Injection SQL** | Filtre malveillant dans `topic` | Requêtes paramétrées via SQLAlchemy, aucune concaténation |
| **XSS** | Commentaire contenant du HTML | React échappe par défaut ; `dangerouslySetInnerHTML` interdit ; CSP en production |
| **Déni de service** | `/nlp/analyze` appelé en boucle | Limite de 100 textes par appel, rate limiting (60 req/min), taille de payload bornée |
| **Fuite de données personnelles** | Export contenant des noms d'utilisateurs | Aucun nom stocké ; `author_hash` seulement ; export agrégé uniquement |
| **Réidentification** | Corpus publié | Aucun texte brut versionné ; manifeste = identifiants + empreintes |
| **Empoisonnement de données** | CSV importé avec doublons massifs | Déduplication par `content_hash`, validation du format, comptage et rejet des lignes invalides |
| **Dépendance compromise** | Package malveillant | Versions épinglées, `pip-audit` en CI, pas de dépendance non maintenue |

---

## 15. Validation de l'architecture

### 15.1 Checklist de revue (à faire signer par l'encadrant)

- [x] Chaque exigence fonctionnelle est portée par un composant identifié (§13).
- [x] Chaque attribut de qualité a une traduction architecturale (§1) et une preuve (§13).
- [x] Aucun composant ne détient deux responsabilités incompatibles (API vs worker).
- [x] Le modèle est remplaçable sans modification du schéma ni de l'API (ADR-004).
- [x] La démonstration ne dépend d'aucune API payante (ADR-005, `ReplayConnector`).
- [x] Les données personnelles sont minimisées dès le schéma (§10.2).
- [x] Le déploiement tient en une commande (ADR-007).
- [ ] Revue par l'encadrant — **en attente de validation** (critère S3).

### 15.2 Risques techniques et réponses

| Risque | Réponse architecturale |
| :-- | :-- |
| Le modèle ne tient pas en mémoire sur la machine de démonstration | Modèle servi en batch de 32, chargement unique au démarrage du worker, repli baseline |
| Les agrégats deviennent lents à 100 000 commentaires | Agrégats incrémentaux par fenêtre, index `(event_id, window_start)`, cache Redis optionnel |
| Un connecteur change de format | Interface `Connector.fetch() -> Iterator[RawMessage]` + tests de contrat par connecteur |
| Le corpus football n'est pas prêt en S7 | Le pipeline accepte n'importe quel CSV au schéma §5.1 ; la démonstration utilise un corpus de secours étiqueté `synthetic` |

### 15.3 Ce qui est volontairement différé

| Sujet | Raison | Jalon possible |
| :-- | :-- | :-- |
| Authentification multi-utilisateurs, rôles | Hors périmètre MVP | Après S10 |
| WebSocket / streaming permanent | Coût et quotas (ADR-005) | Extension |
| Stockage des embeddings (pgvector) | Aucun besoin de recherche sémantique dans le MVP | Extension |
| Orchestration (Airflow/Prefect) | Un ordonnanceur in-process suffit | Extension |

---

## 16. Conclusion

L'architecture répond aux trois questions que le jury posera :

1. **Où est la valeur ?** Dans le pipeline NLP et l'interprétation par sujet, pas dans l'infrastructure.
2. **Pourquoi ces choix ?** Chaque décision structurante est un ADR avec ses alternatives et ses conséquences (PostgreSQL plutôt que MongoDB, lots plutôt que streaming, interface de modèle plutôt que modèle unique).
3. **Comment prouve-t-on que ça marche ?** Par la matrice de traçabilité (§13) : chaque exigence a un composant et un test associés.

Le jalon S4 peut démarrer : créer les tables, implémenter `CsvConnector` et `BaselineModel`, exposer `/events` et `/nlp/analyze`, et afficher la première prédiction dans le dashboard.
