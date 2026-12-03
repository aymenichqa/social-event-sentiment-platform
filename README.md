# Mioevents

**Dépôt Git :** `social-event-sentiment-platform` — nom conservé (DEC-001).

Plateforme d'analyse des sentiments et de détection de tendances sur les réseaux sociaux pour les événements sportifs de football.

**Binôme :** Ihssane Moutchou et Aymen Ichqarrane — projet académique (PFA).

**Nom du produit :** **Mioevents** — le dépôt Git garde son nom actuel (DEC-001), la documentation utilise Mioevents.

**Documentation de référence :** `docs/` — une seule série de treize documents numérotés de 00 à 12, index et ordre de lecture dans `docs/README.md`. Le document `12_VISION_DIVISION_CONFORMITE.md` contient la vision, la division du travail entre les deux personnes et la matrice de conformité aux consignes des deux modules.

**Anciens documents :** `docs/historique/` — sept documents au texte conservé, liens internes mis à jour, en lecture seule, pour l'historique.

## Présentation

Ce projet vise à concevoir et développer une plateforme de **Social Listening** spécialisée dans les événements de football.

Elle collecte, traite et analyse automatiquement les commentaires et publications des réseaux sociaux afin d'extraire les opinions du public, d'identifier les sujets les plus engagés et de détecter les moments marquants des conversations.

Les commentaires proviennent de multiples langues et écritures : **arabe, Darija marocaine, Arabizi, français, anglais et commentaires mixtes**.

## Objectifs

- Collecter les données depuis des sources sociales autorisées.
- Préparer et annoter des datasets multilingues.
- Nettoyer et normaliser le texte (gestion des emojis, Arabizi, dialectes).
- Construire et évaluer des modèles de classification des sentiments (3 classes : positif, négatif, neutre).
- Extraire les mots-clés et les sujets les plus fréquents.
- Détecter les pics d'activité conversationnelle et les corréler aux événements du match.
- Visualiser les résultats dans un dashboard interactif.

## Architecture du projet

```
src/mioevents/
  ingestion/       # Collecte et stockage des données
  preprocessing/   # Nettoyage et normalisation du texte
  nlp/             # Modèles NLP : sentiment, mots-clés, détection de langue
  evaluation/      # Évaluation des modèles et rapports
  streaming/       # Lecture des flux de données
  alerts/          # Détection de pics et notifications

data/
  raw/         # Données brutes collectées
  interim/     # Données intermédiaires (nettoyées)
  processed/   # Données prêtes pour l'entraînement

docs/             # Documentation de référence (00 à 12 + index)
docs/historique/   # Anciens documents, texte conservé
frontend/      # Interface web et dashboard
scripts/       # Scripts utilitaires
notebooks/     # Analyses exploratoires et prototypes
reports/       # Rapports d'évaluation et résultats
```

## Installation

```bash
python -m venv .venv
.venv/Scripts/activate
pip install -e ".[dev]"
pytest
```

## Modes de travail

- **Base exécutable** : le paquet `mioevents` s'installe et un premier test passe (J1).
- **Étape suivante** : implémentation progressive des modules (ingestion, preprocessing, nlp, evaluation, streaming, alerts).
- **Dashboard** : interface web interactive construite avec les résultats du pipeline.

## Contenu de ce dépôt

- `README.md` : ce document.
- `docs/` : documentation de référence Mioevents (treize documents numérotés, index dans `docs/README.md`).
- `docs/historique/00_audit_squelette_et_architecture.md` : audit du squelette et de l'architecture de départ.
- `docs/historique/01_cahier_des_charges.md` : cahier des charges v1.0 (semaine 1).
- `docs/historique/02_etat_de_lart_et_sources.md` : état de l'art, inventaire des sources et choix argumenté du dataset (semaine 2).
- `docs/historique/03_architecture_et_conception.md` : architecture C4/UML, modèle de données et décisions d'architecture (semaine 3).
- `docs/historique/04_fiche_de_cadrage_remplie.md` : fiche de suivi de l'encadrant remplie (30 questions, jalon 1).
- `docs/historique/05_compte_rendu_semaine2.md` : compte rendu d'avancement de la semaine 2 (livrable L2).
- `docs/historique/CDC_v0.1.md` : première version du cahier des charges, conservée pour historique.
- `requirements.txt` : dépendances Python (liste historique).
- `pyproject.toml` : paquet installable, dépendances épinglées et configuration des tests.
- `.gitignore` : fichiers à ignorer (données brutes, fichiers de cache, variables d'environnement).
- `src/mioevents/` : paquet Python du projet (base installable).
- `data/`, `reports/`, `notebooks/`, `scripts/`, `frontend/` : fichiers générés ou à créer.

## Documentation par jalon (historique)

Ces documents sont dans `docs/historique/` ; ils ne sont plus la référence du projet.

| Semaine | Document | Critère de validation |
| :-- | :-- | :-- |
| — | `docs/historique/00_audit_squelette_et_architecture.md` | État des lieux, écarts et plan de remédiation |
| 1 | `docs/historique/01_cahier_des_charges.md` | Périmètre et utilisateurs définis |
| 2 | `docs/historique/02_etat_de_lart_et_sources.md` | Sources et contraintes documentées |
| 3 | `docs/historique/03_architecture_et_conception.md` | Architecture validée (C4 / UML) |
| 1–3 | `docs/historique/04_fiche_de_cadrage_remplie.md` | Fiche de suivi (30 questions) prête pour la revue |
| 2 | `docs/historique/05_compte_rendu_semaine2.md` | Compte rendu L2 : état réel et écarts déclarés |

## Licence

Projet académique (PFA) - À adapter selon les besoins de l'établissement.
