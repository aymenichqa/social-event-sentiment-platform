# 05 — Modèle de données de Mioevents

**Projet :** Mioevents
**Document :** 05_DATA_MODEL
**Version :** 1.0 — proposition de référence
**Date :** 03/12/2026
**Rédaction :** Ihssane Moutchou, Aymen Ichqarrane
**Encadrant :** Larhlimi Abderrahim — **Établissement :** EMSI
**Statut :** proposition à valider (voir §11). Aucune migration n'est appliquée à la date de ce document.

---

## 1. Rôle du modèle et principe directeur

Le modèle de données est la pièce qui rend les deux profils d'exécution compatibles. Il est donc **commun** : les mêmes entités, les mêmes noms, les mêmes identifiants, dans le profil PFA et dans le profil Big Data.

Deux principes le gouvernent :

1. **Une seule vérité par concept.** Le sentiment est le sentiment, dans la base de service comme dans l'historique. Aucun composant ne définit son propre vocabulaire.
2. **Le brut et le dérivé ne se mélangent pas.** Le texte d'origine est immuable ; le texte normalisé est recalculable ; l'analyse est datée et versionnée.

**Ce que ce document n'est pas.** Ce n'est pas un script de migration : aucun fichier n'est créé ou modifié à la date de ce document. Le langage de définition ci-dessous est une **proposition** à exécuter quand la mission l'autorisera.

---

## 2. Modèle conceptuel

```mermaid
erDiagram
    EVENTS ||--o{ EVENT_ENTITIES : reference
    EVENTS ||--o{ SOURCES : configure
    EVENTS ||--o{ COMMENTS : regroupe
    EVENTS ||--o{ TREND_WINDOWS : agrege
    EVENTS ||--o{ MATCH_FACTS : documente
    EVENTS }o--o{ TEAMS : oppose
    TEAMS ||--o{ PLAYERS : compose
    SOURCES ||--o{ COLLECTION_JOBS : declenche
    COLLECTION_JOBS ||--o{ COMMENTS : ingere
    COMMENTS ||--|| COMMENT_ANALYSIS : analyse
    COMMENTS ||--o{ COMMENT_TOPICS : aborde
    TOPICS ||--o{ COMMENT_TOPICS : classe
    TREND_WINDOWS ||--o{ ALERTS : provoque
    ALERTS }o--o{ MATCH_FACTS : correle
    COLLECTION_JOBS ||--o{ DATASET_MANIFESTS : trace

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
    }
    COMMENT_ANALYSIS {
        uuid id PK
        uuid comment_id FK
        text sentiment
        numeric confidence
        text model_version
        timestamptz analyzed_at
    }
    TREND_WINDOWS {
        uuid id PK
        uuid event_id FK
        timestamptz window_start
        int volume
        numeric negative_ratio
        numeric anomaly_score
    }
```

Le diagramme est volontairement limité aux entités qui portent le parcours. Les entités de service du profil Big Data sont décrites au §7, pas ici, parce qu'elles ne changent pas les concepts.

---

## 3. Tables du socle commun

| Table | Rôle | Colonnes clés | Contraintes | Index |
| :-- | :-- | :-- | :-- | :-- |
| `events` | Un match | `id`, `name`, `starts_at`, `ends_at`, `competition`, `status` | `starts_at < ends_at` | `(starts_at)` |
| `teams` | Équipes | `id`, `name`, `country` | `name` non vide | `(lower(name))` |
| `players` | Joueurs | `id`, `team_id`, `name`, `position` | `team_id` facultatif | `(lower(name))` |
| `event_entities` | Entités suivies | `event_id`, `type`, `label`, `aliases` | `type` dans un ensemble fermé | `(event_id, type)` |
| `sources` | Configuration de collecte | `event_id`, `kind`, `external_ref`, `enabled` | `kind` dans un ensemble fermé | `(event_id)` |
| `collection_jobs` | Exécution de collecte | `status`, `started_at`, `finished_at`, `items_ingested`, `error` | `status` dans un ensemble fermé | `(status, started_at)` |
| `comments` | Message brut et normalisé | `content_hash` **unique**, `text_raw`, `text_normalized`, `lang`, `script`, `published_at` | `published_at` non futur | `(event_id, published_at)`, `(event_id, lang)` |
| `comment_analysis` | Prédiction | `comment_id`, `sentiment`, `confidence`, `model_version` | `confidence` entre 0 et 1 | `(sentiment)`, `(comment_id)` |
| `topics` | Thèmes football | `code`, `label`, `keywords` | `code` unique | `(code)` |
| `comment_topics` | Association | `comment_id`, `topic_id`, `score` | Clé primaire composite | `(topic_id, score)` |
| `trend_windows` | Agrégat de 2 minutes | `window_start`, `volume`, `negative_ratio`, `anomaly_score` | Unique par événement et fenêtre | `(event_id, window_start)` |
| `alerts` | Pic confirmé | `window_id`, `level`, `acknowledged` | `level` dans un ensemble fermé | `(acknowledged, created_at)` |
| `match_facts` | Fait de match | `event_id`, `kind`, `minute`, `description` | `minute` entre 0 et 120 | `(event_id, minute)` |
| `dataset_manifests` | Traçabilité des jeux | `name`, `version`, `license`, `sha256`, `rows`, `kappa` | `(name, version)` unique | `(name, version)` |

---

## 4. Dictionnaire des colonnes sensibles

| Table.colonne | Type | Nullable | Règle | Pourquoi |
| :-- | :-- | :-: | :-- | :-- |
| `comments.text_raw` | text | non | Immuable après insertion | Preuve de ce que le pipeline a transformé |
| `comments.text_normalized` | text | oui | Recalculable par version de normalisation | Permet de rejouer un prétraitement |
| `comments.content_hash` | char(64) | non | Unique, calculé sur le texte normalisé et la source | Idempotence des collectes |
| `comments.author_hash` | char(64) | non | Haché avec sel, jamais réversible | Minimisation des données personnelles |
| `comments.raw_payload` | jsonb | oui | Conservé pour audit, purgé à 90 jours | Évite trente colonnes pour un payload instable |
| `comments.lang` | text | non | Ensemble fermé : `ar`, `fr`, `en`, `mixed` | Filtre et agrégat |
| `comments.script` | text | non | Ensemble fermé : `arabic`, `latin`, `mixed` | Robustesse par script |
| `comment_analysis.model_version` | text | non | Identifiant de version daté | Aucune prédiction anonyme |
| `comment_analysis.confidence` | numeric | non | Entre 0 et 1 | Interprétation du score |
| `trend_windows.anomaly_score` | numeric | oui | Calculé à l'écriture | Détection de pic reproductible |
| `dataset_manifests.license` | text | non | Licence exacte avec statut de confirmation | Conformité |

**Deux choix de type à expliquer au jury.** `jsonb` est utilisé pour le payload brut, parce qu'une réponse d'API change de forme et qu'on ne veut pas trente colonnes fragiles. Mais tout ce qui est filtré ou joint reste typé et indexé : on ne met pas « tout en JSON ». Et `char(64)` pour les empreintes, parce qu'une empreinte de texte doit être stable, unique et comparable entre profils.

---

## 5. Proposition de définition (non appliquée)

Cette section décrit la structure attendue. Elle n'est **pas exécutée** à la date de ce document.

```sql
-- Proposition — à exécuter après autorisation
CREATE TABLE events (
    id            uuid PRIMARY KEY,
    name          text NOT NULL,
    starts_at     timestamptz NOT NULL,
    ends_at       timestamptz NOT NULL,
    competition   text,
    status        text NOT NULL DEFAULT 'draft',
    created_at    timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT events_window CHECK (starts_at < ends_at)
);

CREATE TABLE comments (
    id               uuid PRIMARY KEY,
    event_id         uuid NOT NULL REFERENCES events(id),
    source_id        uuid NOT NULL REFERENCES sources(id),
    external_id      text NOT NULL,
    content_hash     char(64) NOT NULL UNIQUE,
    text_raw         text NOT NULL,
    text_normalized  text,
    raw_payload      jsonb,
    author_hash      char(64) NOT NULL,
    lang             text NOT NULL,
    script           text NOT NULL,
    published_at     timestamptz NOT NULL,
    collected_at     timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT comments_no_future CHECK (published_at <= now())
);

CREATE INDEX comments_event_published ON comments (event_id, published_at);
CREATE INDEX comments_event_lang      ON comments (event_id, lang);

CREATE TABLE comment_analysis (
    id             uuid PRIMARY KEY,
    comment_id     uuid NOT NULL UNIQUE REFERENCES comments(id) ON DELETE CASCADE,
    sentiment      text NOT NULL,
    confidence     numeric(4,3) NOT NULL,
    model_version  text NOT NULL,
    analyzed_at    timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT analysis_label CHECK (sentiment IN ('positive','negative','neutral')),
    CONSTRAINT analysis_conf  CHECK (confidence >= 0 AND confidence <= 1)
);

CREATE TABLE trend_windows (
    id              uuid PRIMARY KEY,
    event_id        uuid NOT NULL REFERENCES events(id),
    window_start    timestamptz NOT NULL,
    volume          integer NOT NULL,
    negative_ratio  numeric(4,3),
    anomaly_score   numeric(6,3),
    UNIQUE (event_id, window_start)
);
```

**Une contrainte qui vaut d'être signalée.** `comments_no_future` refuse un commentaire horodaté dans le futur. C'est une protection contre les erreurs de fuseau horaire, qui sont fréquentes dans les API et qui faussent toute la série temporelle.

---

## 6. Cycle de vie d'un commentaire

| Étape | Ce qui est écrit | Ce qui peut être modifié | Ce qui ne l'est jamais |
| :-- | :-- | :-- | :-- |
| Collecte | `text_raw`, `external_id`, `published_at`, `raw_payload` | Rien | Le texte brut |
| Normalisation | `text_normalized`, `content_hash`, `lang`, `script` | Le normalisé, par version | Le brut |
| Analyse | `comment_analysis` | Rien (une analyse est datée) | Une analyse passée |
| Réanalyse | Nouvelle ligne d'analyse avec une nouvelle version | Ajout seulement | L'analyse précédente n'est pas écrasée |
| Agrégation | `trend_windows` | Recalcul par fenêtre | La fenêtre d'un événement clos n'est pas réécrite sans trace |
| Purge | Suppression de `text_raw` et `raw_payload` à 90 jours | Selon la politique | Les agrégats ne sont pas purgés |

**Pourquoi une nouvelle analyse plutôt qu'une mise à jour.** Si l'on écrase une analyse, on perd la possibilité d'expliquer un chiffre publié la semaine précédente. Une nouvelle ligne datée coûte un peu d'espace et rend le rapport défendable.

---

## 7. Profil Big Data : couches médaillon imposées et partitions

Ces trois couches ne sont pas une extension libre : le CDC du module Big Data **impose** le médaillon Bronze, Silver et Gold sur Delta Lake ou Iceberg, et place les contrôles Great Expectations **à l'entrée de Silver**.

```mermaid
flowchart LR
    BR["Couche brute<br/>payload conservé, immuable"] --> SI["Couche normalisée<br/>texte, langue, script, empreinte"]
    SI --> GO["Couche agrégée<br/>fenêtres, sujets, entités"]
    GO --> SERV[("Base de service<br/>PostgreSQL")]
    GO --> VIZ["Restitution décisionnelle"]
```

| Couche | Contenu | Partition | Clé de fusion | Rétention |
| :-- | :-- | :-- | :-- | :-- |
| Brute | Payload et texte brut | par date de collecte et source | `source_id` + `external_id` | 90 jours |
| Normalisée | Texte normalisé, langue, script, empreinte | par date d'événement et langue | `content_hash` | 1 an |
| Agrégée | Fenêtres, sujets, entités, alertes | par événement et mois | `event_id` + `window_start` | sans limite |

**Évolution de schéma.** L'ajout d'une colonne est autorisé ; la suppression et le renommage passent par une nouvelle version de table, avec une vue de compatibilité. Un champ supprimé sans version rend les anciens rapports non reproductibles.

**Pourquoi des partitions par date et par événement.** Parce que les requêtes réelles du module Big Data portent sur un match ou sur une période : partitionner par autre chose (par source, par langue) multiplierait les petits fichiers sans accélérer ces requêtes.

---

## 8. Tables propres au profil Big Data

| Table | Rôle | Colonnes clés | Note |
| :-- | :-- | :-- | :-- |
| `ingest_batches` | Trace d'un lot d'ingestion | `id`, `source_id`, `window`, `status`, `items`, `started_at`, `finished_at` | Rend une ingestion rejouable et auditable |
| `quality_results` | Résultat d'un contrôle | `batch_id`, `check_name`, `status`, `failed_rows`, `details` | Rend un rejet explicable |
| `model_runs` | Exécution d'entraînement | `model_name`, `version`, `dataset_version`, `metrics`, `started_at` | Rend une métrique traçable |
| `serving_snapshots` | Projection vers la base de service | `event_id`, `window_start`, `payload_hash`, `projected_at` | Prouve que le service a été alimenté par l'historique |
| `catalog_entries` | Catalogue des tables Gold | `table_name`, `owner`, `description`, `lineage`, `freshness` | Rend le catalogue exigé par le CDC consultable, pas décoratif |
| `purge_runs` | Exécution d'une purge | `scope`, `cutoff`, `deleted_rows`, `run_at` | Prouve que la rétention à 90 jours est appliquée |

**Une règle d'écriture, déjà énoncée dans `04_ARCHITECTURE.md`.** Le pipeline écrit dans l'historique, puis projette vers la base de service. Jamais l'inverse : sinon, l'historique devient une copie partielle du service et ne peut plus servir de preuve.

**Ce que le CDC impose à ce modèle.** Le catalogue de métadonnées, la sécurité et le RGPD ne sont pas des annexes : ils deviennent des tables et des exécutions tracées. Une rétention annoncée sans `purge_runs` est une intention ; un catalogue annoncé sans `catalog_entries` est une diapositive.

---

## 9. Requêtes de référence

| Requête | Ce qu'elle doit produire | Index utilisé |
| :-- | :-- | :-- |
| Volume et polarité d'un événement sur une fenêtre | Total, parts de sentiment | `(event_id, published_at)` |
| Série par fenêtre de 2 minutes | Points horodatés | `(event_id, window_start)` |
| Top sujets d'un événement | Volume et part de négatif par thème | `(topic_id, score)` |
| Classement des entités | Volume et part de négatif par entité | `(event_id, type)` |
| Commentaires d'une fenêtre | Page de commentaires triés par heure | `(event_id, published_at)` |
| Contrôle de fuite | Intersection d'empreintes entre splits | `(content_hash)` |
| Comparaison de deux matchs | Deux séries alignées sur la minute de jeu | `(event_id, window_start)` |

**Ce qu'aucune requête ne fait.** Aucune requête de lecture ne déclenche un calcul d'apprentissage. Le NLP est exécuté à l'écriture. C'est ce qui garantit un temps de réponse borné, même avec plusieurs dizaines de milliers de commentaires.

---

## 10. Risques du modèle

| # | Risque | Effet | Réponse |
| :-: | :-- | :-- | :-- |
| D1 | Un texte brut est modifié après collecte | Perte de traçabilité | Aucune mise à jour du brut, contrôle en base |
| D2 | Deux analyses coexistent sans version | Chiffre non interprétable | `model_version` obligatoire, analyse datée |
| D3 | Une empreinte change entre deux profils | Doublons ou pertes | Même fonction de calcul, test de conformité |
| D4 | Les fuseaux horaires diffèrent | Série temporelle faussée | Stockage en temps universel, contrôle de non-futur |
| D5 | L'historique et le service divergent | Deux vérités | Une seule règle d'écriture, instantané de projection |
| D6 | Le schéma évolue sans version | Anciens rapports non reproductibles | Version de table et vue de compatibilité |
| D7 | La purge supprime des agrégats | Comparaison impossible | Purge limitée au brut et au payload |

---

## 11. Décisions en attente d'approbation

| ID | Question | Qui valide |
| :-- | :-- | :-- |
| DEC-032 | Valider le modèle conceptuel du §2 comme modèle commun aux deux modules | Encadrant |
| DEC-033 | Confirmer l'empreinte `content_hash` comme clé d'idempotence | Encadrant |
| DEC-034 | Trancher la durée de rétention des agrégats (sans limite ou 2 ans) | Encadrant |
| DEC-035 | Trancher l'ajout de la table des faits de match dans le MVP ou seulement côté Big Data | Encadrant |
| DEC-036 | Valider la règle « historique puis projection », jamais l'inverse | Encadrant |
| DEC-037 | Trancher la version de Python avant toute migration | Encadrant et binôme |

**Question ouverte à porter au responsable :** la table `match_facts` (chronologie du match) est-elle indispensable au MVP, ou peut-elle rester une extension ? Elle sert la corrélation entre pics et faits de match (REQ-F-23), qui est une priorité « devrait ». La réponse dépend de la disponibilité des chronologies, qui n'est pas garantie à ce jour.
