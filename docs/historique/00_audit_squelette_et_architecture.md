# Audit du squelette et de l'architecture — point de départ

**Projet :** Plateforme d'analyse de sentiments et de détection de tendances sur les réseaux sociaux pour les événements sportifs (football)
**Étudiants :** Ihssane Moutchou, Aymen Ichqarrane — **Encadrant :** Larhlimi Abderrahim — **Établissement :** EMSI
**Dépôt :** `social-event-sentiment-platform` — branche `main`
**Date de l'audit :** 27/11/2026
**Périmètre audité :** arborescence, 17 fichiers suivis par Git, 4 commits, `README.md`, `docs/historique/CDC_v0.1.md`, `requirements.txt`, `.gitignore`, configuration éditeur.
**Hors périmètre :** aucun code métier n'existe encore, l'audit porte donc sur la structure, la cohérence documentaire et les décisions manquantes.

---

## 1. Méthode

L'audit a été mené par inspection directe du dépôt (fichiers suivis, contenu, encodage, historique Git) et par confrontation à trois référentiels :

1. les trois jalons du planning (S1 besoins, S2 état de l'art et sources, S3 architecture) ;
2. la stack annoncée dans le `README.md` (React, FastAPI, Transformers/CamemBERT, MongoDB ou PostgreSQL, Docker, pytest) ;
3. les règles de qualité attendues sur un livrable PFA : exigences testables, traçabilité, reproductibilité, sécurité et vie privée.

Chaque constat est rattaché à une **preuve** (fichier, ligne, commande) et à une **priorité** :

| Priorité | Signification |
| :-- | :-- |
| **P0** | Bloque le jalon suivant ou rend le livrable non évaluable |
| **P1** | Défaut certain à corriger avant la phase d'implémentation (S4–S5) |
| **P2** | Dette de qualité à traiter pendant l'implémentation |

---

## 2. Inventaire factuel de l'existant

```
social-event-sentiment-platform/
├── README.md
├── requirements.txt
├── .gitignore
├── .vscode/settings.json
├── docs/
│   └── CDC_v0.1.md
├── data/{raw,interim,processed,external}/.gitkeep
└── src/social_sentiment/
    ├── __init__.py            (version 0.1.0)
    ├── ingestion/__init__.py
    ├── preprocessing/__init__.py
    ├── nlp/__init__.py
    ├── evaluation/__init__.py
    ├── streaming/__init__.py
    └── alerts/__init__.py
```

| Indicateur | Valeur mesurée |
| :-- | :-- |
| Fichiers suivis par Git | 17 |
| Commits | 4 (`1fdeeb1`, `b5e6121`, `f8d7482`, `115105d`) |
| Packages Python | 7 (tous réduits à un `__init__.py`) |
| Lignes de logique métier | 0 |
| Tests | 0 |
| Diagrammes (UML/C4) | 0 |
| Décisions d'architecture consignées (ADR) | 0 |
| Datasets identifiés dans le dépôt | 0 |
| Dépendances déclarées | 9 (`numpy`, `pandas`, `matplotlib`, `seaborn`, `scikit-learn`, `jupyter`, `python-dotenv`, `pytest`, `requests`) |
| État Git | `main` synchronisée avec `origin/main`, arbre de travail propre |

**Interprétation.** Le dépôt est un *squelette de structure* : les frontières de domaines sont posées et versionnées, mais aucune brique n'est exécutable. C'est un bon point de départ pour un *walking skeleton*, à condition de le rendre exécutable dès la semaine 4.

---

## 3. Ce qui est solide et doit être conservé

| # | Point fort | Pourquoi c'est un atout |
| :-- | :-- | :-- |
| F1 | Découpage par domaine (`ingestion`, `preprocessing`, `nlp`, `evaluation`, `streaming`, `alerts`) | Correspond aux modules A/B/C du sujet et permet de travailler en parallèle sans conflits |
| F2 | Séparation `data/{raw,interim,processed,external}` | Impose le pipeline de préparation attendu en S4 et évite de mélanger brut et préparé |
| F3 | `.gitignore` qui exclut `data/raw/*` et `data/processed/*` | Conforme à la contrainte licence/vie privée : aucun corpus brut ne doit être publié |
| F4 | `README.md` déjà rédigé, lisible, avec objectifs et arborescence | Base directe pour la soutenance et l'installation |
| F5 | Dépôt distant déjà créé et branché | Le livrable « code Git » est amorcé, l'historique est propre |
| F6 | Choix de stack cohérent avec le sujet (FastAPI + Transformers + Docker) | Crédible devant un jury et adapté à un PFA de 10 semaines |

---

## 4. Constats de non-conformité

### 4.1 Bloquants (P0)

| # | Constat | Preuve | Impact |
| :-- | :-- | :-- | :-- |
| P0-1 | **Aucun code exécutable.** Les 7 packages ne contiennent qu'une docstring ; `nlp/__init__.py` déclare même `__all__ = ["sentiment_classifier", "keyword_extractor", "language_identifier"]` alors qu'aucun de ces modules n'existe. | `src/social_sentiment/nlp/__init__.py` | Un `import` de ces symboles échoue ; le « walking skeleton » demandé par la démarche n'existe pas encore. |
| P0-2 | **Le cahier des charges v0.1 n'est pas évaluable.** Aucune exigence non fonctionnelle chiffrée, pas de hors-périmètre explicite, pas de user stories priorisées, pas de critères d'acceptation mesurables. | `docs/historique/CDC_v0.1.md` §6–§8 | Le critère de validation S1 (« périmètre et utilisateurs définis ») n'est que partiellement rempli. |
| P0-3 | **Le stockage n'est pas tranché** : « MongoDB ou PostgreSQL » dans le README, aucune décision. | `README.md`, ligne « Stockage & messagerie » du planning | Impossible de concevoir le schéma de données, les index et les requêtes d'agrégation temporelle (S3/S4). |
| P0-4 | **Aucun dataset identifié ni licencié** dans le dépôt. | Recherche `dataset` dans le dépôt : 0 résultat | Le jalon S2 (« sources et contraintes documentées ») est vide, et la S4 ne peut pas démarrer. |
| P0-5 | **Aucune architecture représentée** : pas de diagramme de contexte, de conteneurs, de classes, de séquence ni de schéma de données. | `docs/` ne contient que `CDC_v0.1.md` | Le critère S3 (« architecture validée ») n'est pas démontrable. |

### 4.2 Défauts certains (P1)

| # | Constat | Preuve | Impact |
| :-- | :-- | :-- | :-- |
| P1-1 | **`requirements.txt` incohérent avec la stack annoncée et non épinglé.** Aucune version, pas de `fastapi`, `uvicorn`, `pydantic`, `sqlalchemy`/`motor`, `transformers`, `torch`, `datasets`, `httpx`, ni outil de qualité. | `requirements.txt` | Installation non reproductible ; l'API et le volet IA ne peuvent pas tourner. |
| P1-2 | **Encodage cassé dans deux fichiers Python** (`ISO-8859` au lieu d'UTF-8) : `R�seaux`, `�v�nements`. | `file src/social_sentiment/__init__.py` → *ISO-8859 text* | Accents illisibles, risque d'erreur à l'import sous Python 3, diffs illisibles. **Corrigé dans ce commit.** |
| P1-3 | **Titre du CDC altéré** : « Document de César Cour (CDC) » et « Plafond du projet » (au lieu de « Périmètre »). | `docs/historique/CDC_v0.1.md`, lignes 1 et 3 | Erreur visible en soutenance ; le document n'est pas citable en l'état. **Remplacé par `01_cahier_des_charges.md`.** |
| P1-4 | **Dossiers annoncés mais absents du dépôt distant** : `configs/`, `frontend/`, `notebooks/`, `reports/`, `scripts/`, `tests/` sont vides, donc non suivis par Git. | `find configs frontend notebooks reports scripts tests -type f` → 0 | Le `README.md` décrit une arborescence qui n'existe pas dans un clone neuf ; pas de point d'entrée pour les tests. |
| P1-5 | **Projet non packagé** : pas de `pyproject.toml`, `src/` n'est pas installable, pas de `conftest.py`, pas de configuration `pytest`. | Absence de fichier | `pytest` ne trouvera pas le package sans bidouille de `sys.path` ; la reproductibilité notée dans le barème est fragilisée. |
| P1-6 | **Environnement local en Python 3.14.4** alors que l'écosystème IA (PyTorch, certains wheels) est plus sûr en 3.11/3.12. | `python --version` → 3.14.4 | Risque de blocage à l'installation de `torch`/`transformers` en S5. |

### 4.3 Dette (P2)

| # | Constat | Impact |
| :-- | :-- | :-- |
| P2-1 | Pas d'ADR (décisions d'architecture), pas de `CHANGELOG`, pas de `LICENSE`. | Décisions non traçables devant le jury |
| P2-2 | `Docker` et `pytest` annoncés dans le sujet mais aucun `Dockerfile`, `docker-compose.yml` ni CI. | Livrable « installation » incomplet |
| P2-3 | Pas de `.env.example` ; la gestion de configuration (clés API YouTube) n'est pas définie. | Risque de fuite de secret ou de blocage à la première collecte |
| P2-4 | `.vscode/settings.json` code en dur un chemin Windows (`.venv/Scripts/python.exe`). | Casse sur macOS/Linux, gêne un binôme ou le jury |
| P2-5 | Le CDC v0.1 n'est ni daté ni versionné sémantiquement (v0.1 sans date, sans auteur). | Traçabilité documentaire faible |

---

## 5. Matrice de conformité aux trois jalons

| Semaine | Critère officiel | État avant audit | Preuve du manque | Après ce travail |
| :-- | :-- | :-- | :-- | :-- |
| 1 | Périmètre et utilisateurs définis | ⚠️ Partiel | Utilisateurs listés sans persona ni parcours ; pas de hors-périmètre ; exigences non testables | ✅ `01_cahier_des_charges.md` : personas, périmètre in/out, MoSCoW, NFR chiffrées, critères d'acceptation |
| 2 | Sources et contraintes documentées | ❌ Absent | 0 dataset cité dans le dépôt | ✅ `02_etat_de_lart_et_sources.md` : 11 sources inventoriées, licences, quotas API, ADR dataset argumenté |
| 3 | Architecture validée | ❌ Absent | Aucun diagramme, aucune décision technique | ✅ `03_architecture_et_conception.md` : C4 (contexte, conteneurs, composants), UML (cas d'usage, classes, séquence, états), modèle de données, contrats d'API, 7 ADR |

---

## 6. Architecture cible (correction du squelette)

Le découpage existant est conservé ; il est complété par trois paquets transverses et par les points d'entrée manquants.

```
social-event-sentiment-platform/
├── pyproject.toml                  # [AJOUT] packaging + ruff + pytest + mypy
├── docker-compose.yml              # [AJOUT] api + db + redis + worker + frontend
├── Dockerfile                      # [AJOUT]
├── .env.example                    # [AJOUT] variables attendues, sans valeur
├── configs/
│   ├── settings.yaml               # seuils (fenêtre de pics, batch, seuil d'alerte)
│   └── label_studio_config.xml     # [AJOUT] taxonomie d'annotation
├── data/                           # inchangé (jamais versionné)
├── docs/
│   ├── 00_audit_squelette_et_architecture.md
│   ├── 01_cahier_des_charges.md
│   ├── 02_etat_de_lart_et_sources.md
│   ├── 03_architecture_et_conception.md
│   └── adr/                        # [AJOUT] 1 fichier par décision
├── frontend/                       # [AJOUT] React + Vite + TypeScript
│   └── src/
├── notebooks/                      # exploration uniquement, jamais importé par src/
├── reports/                        # métriques JSON + figures générées
├── scripts/                        # CLI : ingest, prepare, train, evaluate, seed
├── tests/
│   ├── conftest.py
│   ├── unit/
│   └── integration/
└── src/social_sentiment/
    ├── api/                        # [AJOUT] FastAPI : routers, schémas, dépendances
    ├── core/                       # [AJOUT] config, logging, erreurs, horloge
    ├── domain/                     # [AJOUT] entités et types métier
    ├── storage/                    # [AJOUT] repositories, migrations
    ├── ingestion/                  # connecteurs (youtube, csv, replay)
    ├── preprocessing/              # normalisation, arabizi, emojis, langue
    ├── nlp/                        # sentiment (baseline + transformers), topics, keywords
    ├── streaming/                  # ordonnanceur de collecte
    ├── alerts/                     # détection de pics et notifications
    └── evaluation/                 # métriques, rapports, analyse d'erreurs
```

**Règles structurantes retenues :**

1. `src/` est installable (`pip install -e .`) : plus de dépendance à `sys.path`.
2. Aucun notebook n'est importé par le code de production ; les notebooks servent à l'exploration et sont reproductibles par un script `make`.
3. Le stockage est décidé (PostgreSQL, cf. ADR-002) : un seul moteur pour les données brutes (JSONB) et les agrégats temporels.
4. Toute donnée brute reste hors Git ; seuls les manifestes (identifiants + empreintes SHA-256) sont versionnés.

---

## 7. Plan de remédiation

| # | Action | Priorité | Jalon cible | Effort |
| :-- | :-- | :-- | :-- | :-- |
| A1 | Trancher le stockage (PostgreSQL) et consigner l'ADR | P0 | S3 | 0,5 j |
| A2 | Rédiger les 3 documents de jalons (ce dépôt) | P0 | S1–S3 | 3 j |
| A3 | Sélectionner et documenter le dataset + protocole d'annotation | P0 | S2/S4 | 1 j |
| A4 | Créer `pyproject.toml`, épingler les dépendances, cible Python 3.11/3.12 | P1 | S4 | 0,5 j |
| A5 | Implémenter le walking skeleton : CSV → nettoyage → baseline → API → 1 page | P0 | S4–S5 | 3 j |
| A6 | Ajouter le premier test d'intégration bout en bout | P1 | S5 | 0,5 j |
| A7 | Corriger l'encodage des fichiers Python et ajouter `.gitkeep` aux dossiers vides | P1 | S4 | 0,1 j |
| A8 | Ajouter `.env.example` et la politique de secrets | P2 | S6 | 0,2 j |
| A9 | Ajouter Docker Compose + CI (lint + tests) | P2 | S7–S8 | 1 j |

---

## 8. Verdict

**L'architecture de départ est saine dans son intention mais inexistante dans son exécution.** Les frontières de domaines sont correctes et doivent être conservées : elles correspondent exactement aux trois modules du sujet (sentiment, topics, événements). En revanche, aucun des trois critères de validation S1–S3 n'était démontrable avant cet audit, et deux décisions structurantes (stockage, dataset) n'étaient pas prises.

Après ce travail :

- **S1** est couvert par un cahier des charges à exigences testables ;
- **S2** est couvert par un inventaire sourcé, licencié et daté, avec une décision de dataset argumentée et falsifiable ;
- **S3** est couvert par une architecture C4/UML complète, un modèle de données et des ADR.

La prochaine étape critique n'est plus documentaire : c'est l'exécution du *walking skeleton* (A5), qui doit tenir en une seule commande et produire une prédiction affichée dans le dashboard.
