# 02 — MVP L2 « MVP mesuré »

**Projet :** Mioevents
**Document :** 02_MVP_L2
**Module :** PFA — Développement et déploiement d'applications intelligentes
**Version :** 1.0 — proposition de référence
**Date :** 03/12/2026
**Rédaction :** Ihssane Moutchou, Aymen Ichqarrane
**Encadrant :** Larhlimi Abderrahim — **Établissement :** EMSI
**Statut :** proposition à valider (voir §14)

---

## 1. Ce que « L2 » signifie exactement

Le livrable L2 n'est pas « une application qui marche ». C'est un **MVP mesuré** : un parcours réel, exécutable depuis un clone, dont on peut lire un score daté et trois échecs analysés.

Trois mots portent la définition :

- **MVP** : le plus petit parcours qui rend service de bout en bout, pas une maquette et pas une démonstration simulée ;
- **mesuré** : au moins une métrique produite par une exécution réelle, avec son dataset, sa version de modèle et sa date ;
- **L2** : le deuxième livrable du module PFA, attendu au terme de la deuxième semaine de travail, soit le **17 décembre 2026**.

Un MVP non mesuré n'est pas un L2. Un MVP mesuré sur des données simulées n'est pas un L2 non plus : la mesure doit porter sur des données réelles, et la simulation éventuelle doit être explicitement étiquetée.

---

## 2. Périmètre du MVP

### 2.1 Dans le périmètre

| Élément | Précision | Exigence |
| :-- | :-- | :-- |
| Un scénario principal réel | Une vidéo YouTube publique, un match, une fenêtre | REQ-F-06 |
| Collecte réelle | YouTube Data API, une page de commentaires minimum | REQ-F-06 |
| Import CSV de secours | Source de première classe, hors ligne | REQ-F-05 |
| Normalisation | Texte brut conservé, texte normalisé produit | REQ-F-10, F-11 |
| Langue et script | Arabe, latin, mixte | REQ-F-12 |
| Sentiment | Trois classes, score de confiance, version de modèle | REQ-F-13 |
| Entités | Joueurs, équipes, hashtags extraits et suivis | REQ-F-02, F-14 |
| Sujets et mots-clés | Thèmes football, top mots-clés | REQ-F-17, F-18 |
| Fenêtres et pics | Fenêtre de 2 minutes, détection d'anomalie | REQ-F-20, F-21 |
| Agent Mioevents Analyst | Question métier, deux outils réels, abstention | REQ-F-40 à F-47 |
| API | `/health` et au moins un endpoint métier | REQ-F-25 |
| Tableau de bord | Volume, sentiment, sujets, pics | REQ-F-25 à F-28 |
| Tests | `pytest`, jeu de 20 cas | REQ-NF-11 |
| Intégration continue | Verte à la fin du L2 | REQ-NF-15 |
| Conteneurisation | Une image qui se construit et démarre | REQ-NF-13 |
| Démonstration | Reproductible depuis un clone, en 15 minutes | REQ-NF-10 |

### 2.2 Hors périmètre du L2

| Élément | Raison | Où il est traité |
| :-- | :-- | :-- |
| Historique multi-matchs | Le MVP traite un événement | `07_BIGDATA_PROPOSAL.md` |
| Orchestrateur de traitements | Hors du chemin critique | `07_BIGDATA_PROPOSAL.md` |
| Portail de qualité bloquant | Un contrôle dans les tests suffit au MVP | `07_BIGDATA_PROPOSAL.md` |
| Tableaux de bord décisionnels | Le tableau de bord produit suffit | `07_BIGDATA_PROPOSAL.md` |
| Comptes multi-utilisateurs | Mono-utilisateur avec clé | Extension |
| Publication automatique | Aucune fonction d'écriture externe | Hors projet |

---

## 3. Architecture du MVP

```mermaid
flowchart LR
    subgraph Sources
        YT["YouTube Data API<br/>commentaires publics"]
        CSV["Fichier CSV<br/>import / rejeu"]
    end

    subgraph Pipeline["Pipeline d'analyse"]
        ING["Collecteur<br/>lots + erreurs"]
        NORM["Normalisation<br/>brut → normalisé"]
        LANG["Langue et script"]
        SENT["SentimentModel<br/>baseline ou transformer"]
        TOP["Sujets et mots-clés"]
        AGG["Fenêtres de 2 min<br/>volume + polarité"]
        PEAK["Détection de pics"]
    end

    subgraph Service
        API["API FastAPI<br/>/health + endpoints métier"]
        AG["Agent Mioevents Analyst<br/>2 outils réels + abstention"]
    end

    subgraph Restitution
        WEB["Tableau de bord React<br/>volume, sentiment, sujets, pics"]
    end

    DB[("PostgreSQL<br/>commentaires + analyses + agrégats")]

    YT --> ING
    CSV --> ING
    ING --> NORM --> LANG --> SENT --> TOP --> AGG --> PEAK
    NORM --> DB
    SENT --> DB
    TOP --> DB
    AGG --> DB
    PEAK --> DB
    DB --> API
    API --> WEB
    API --> AG
    AG --> DB
```

**Trois choix structurants, déjà argumentés dans les documents antérieurs :**

1. **Un seul processus applicatif, deux modes d'exécution.** L'API répond vite ; le traitement des lots ne bloque pas les requêtes. Ce n'est pas une architecture distribuée, c'est une séparation d'exécution.
2. **Le modèle est derrière une interface.** `SentimentModel.predict(texts)` et `version()` : la baseline et le modèle avancé sont interchangeables sans toucher l'API.
3. **Les agrégats sont calculés à l'écriture, jamais à la lecture.** C'est ce qui rend le tableau de bord rapide même avec plusieurs dizaines de milliers de commentaires.

---

## 4. Le parcours principal réel

```mermaid
sequenceDiagram
    autonumber
    actor U as Utilisateur
    participant W as Tableau de bord
    participant A as API
    participant J as Traitement par lots
    participant Y as YouTube Data API
    participant D as Base de données

    U->>W: crée un événement (match, fenêtre, entités)
    W->>A: POST /events
    A->>D: insertion événement + entités
    U->>W: lance la collecte
    W->>A: POST /events/{id}/collect
    A->>J: création du lot (statut en attente)
    A-->>W: 202 + identifiant de lot
    J->>Y: récupération d'une page de commentaires
    Y-->>J: commentaires publics
    J->>D: déduplication par empreinte
    J->>D: normalisation, langue, sentiment, sujets
    J->>D: fenêtres + pics
    J->>D: lot terminé, volume collecté
    U->>W: ouvre le tableau de bord
    W->>A: GET /events/{id}/metrics
    A->>D: lecture des agrégats précalculés
    A-->>W: volume, polarité, sujets, pics
    U->>W: pose une question à l'agent
    W->>A: question + identifiant d'événement
    A->>J: appel des outils (collecte, analyse)
    J-->>A: commentaires + analyses
    A-->>W: réponse citée ou abstention motivée
```

**Le point de vigilance du parcours.** L'étape 8 (déduplication) est celle qui protège toutes les mesures. Sans elle, une relance de collecte gonfle le volume et fausse la polarité. C'est pour cette raison que `REQ-F-07` est prioritaire « doit » et qu'un test dédié existe (`C2`).

---

## 5. L'agent Mioevents Analyst

### 5.1 Rôle

L'agent ne calcule rien lui-même. Il **orchestre des outils** et **met en mots** ce que les outils ont produit, en citant ses sources. Sa valeur est de rendre le tableau de bord interrogeable en langage naturel, sans permettre d'inventer un chiffre.

### 5.2 Outils réels exposés à l'agent

| Outil | Contrat | Ce qu'il ne fait pas |
| :-- | :-- | :-- |
| `collect_event_comments` | `(event_id, limit ≤ 200) → {job_id, collected, duplicates, status}` | Ne normalise pas, n'analyse pas |
| `analyze_texts` | `(texts ≤ 100) → [{label, confidence, model_version, topics}]` | Ne collecte pas, ne stocke pas |
| `get_event_metrics` | `(event_id, window) → {volume, sentiment, top_topics, top_entities}` | Ne recalcule pas le NLP à la lecture |

Trois outils, dont **deux au minimum sont réellement appelés** pour toute réponse non abstenue (REQ-F-41). Le troisième est utilisé quand la question porte sur des agrégats.

### 5.3 Contrat de réponse

```json
{
  "answer": "Sur la fenêtre 60–75 min, le sujet dominant est l'arbitrage, avec 68 % de négatif.",
  "evidence": [
    {"comment_id": "youtube:Ugx…", "excerpt": "l'arbitre m3ndoch niveau", "label": "negative"},
    {"comment_id": "youtube:Ugx…", "excerpt": "même pas une faute", "label": "negative"}
  ],
  "tools_used": ["get_event_metrics", "analyze_texts"],
  "window": {"from": "2026-11-21T20:00:00Z", "to": "2026-11-21T20:15:00Z"},
  "model_version": "baseline-tfidf-lr-v1",
  "abstained": false,
  "reason": null
}
```

Quand l'agent s'abstient, `abstained` vaut `true`, `answer` explique pourquoi, `evidence` peut être vide et `reason` porte un code stable (`volume_insuffisant`, `hors_perimetre`, `modele_indisponible`, `langue_non_couverte`).

### 5.4 Garde-fous

1. **Aucune affirmation sans source.** Une phrase chiffrée sans citation est un défaut bloquant.
2. **Aucune prédiction sportive.** « Qui va gagner » déclenche une abstention, pas une opinion.
3. **Aucun identifiant d'auteur.** Pas de nom, pas de lien de profil, pas d'identifiant de chaîne.
4. **Aucune écriture vers l'extérieur.** L'agent ne publie, ne répond et ne signale rien sur une plateforme.
5. **Aucune extrapolation au-delà de la fenêtre.** Une question sur une période sans données reçoit « pas de données sur cette période ».
6. **La version du modèle est toujours affichée.** Une réponse sans `model_version` n'est pas interprétable.

### 5.5 Règles d'abstention

| Condition | Code | Comportement attendu |
| :-- | :-- | :-- |
| Moins de 20 commentaires analysés sur la fenêtre | `volume_insuffisant` | Explique le volume observé et propose une fenêtre plus large |
| Question hors périmètre (résultat, pronostic, transfert) | `hors_perimetre` | Refuse et rappelle le périmètre |
| Modèle indisponible ou en échec | `modele_indisponible` | Signale l'indisponibilité, ne devine pas |
| Langue ou script non couvert par le modèle | `langue_non_couverte` | Indique la langue détectée et la couverture |
| Aucun commentaire sur la période demandée | `volume_insuffisant` | Répond « aucune donnée » avec la période exacte |

**Pourquoi ce seuil de 20 commentaires ?** Parce qu'en dessous, une proportion de 60 % de négatif repose sur 12 messages : l'intervalle de confiance est trop large pour être présenté comme un constat. Le seuil est une décision de méthode, pas une vérité statistique, et il doit être écrit comme tel.

---

## 6. API du MVP

Base : `/api/v1`. Le MVP expose le strict nécessaire du parcours, et non les vingt et un endpoints décrits dans l'architecture cible.

| Méthode | Chemin | Rôle | Auth | Réponse |
| :-- | :-- | :-- | :-- | :-- |
| `GET` | `/health` | Vivacité et version | Non | `{status, version, model_version, time}` |
| `POST` | `/events` | Créer un événement | Clé | 201 + événement |
| `POST` | `/events/{id}/collect` | Déclencher une collecte | Clé | 202 + identifiant de lot |
| `POST` | `/events/{id}/import` | Importer un CSV | Clé | 201 + rapport d'import |
| `GET` | `/events/{id}/metrics` | Volume, polarité, sujets, entités | Non | Agrégats |
| `GET` | `/events/{id}/timeseries` | Série par fenêtre | Non | Points horodatés |
| `GET` | `/events/{id}/alerts` | Pics confirmés | Non | Liste d'alertes |
| `GET` | `/events/{id}/comments` | Commentaires filtrables, paginés | Non | Page de commentaires |
| `POST` | `/nlp/analyze` | Analyse à la volée (≤ 100 textes) | Clé | Prédictions |
| `POST` | `/agent/ask` | Question à l'agent | Clé | Réponse citée ou abstention |

**Exemple — `GET /health`**

```json
{
  "status": "ok",
  "version": "0.1.0",
  "model_version": "baseline-tfidf-lr-v1",
  "database": "ok",
  "time": "2026-12-04T09:12:44Z"
}
```

**Exemple — `GET /events/{id}/metrics`**

```json
{
  "event_id": "b1f0…",
  "window": {"from": "2026-11-21T19:00:00Z", "to": "2026-11-21T21:00:00Z"},
  "volume": {"total": 4218, "analyzed": 4207},
  "sentiment": {"positive": 0.31, "negative": 0.44, "neutral": 0.25},
  "topics": [
    {"code": "arbitrage", "label": "Arbitrage", "volume": 1120, "negative_ratio": 0.68},
    {"code": "var", "label": "VAR", "volume": 640, "negative_ratio": 0.61}
  ],
  "model_version": "baseline-tfidf-lr-v1",
  "generated_at": "2026-11-21T21:03:12Z"
}
```

**Décision de contrat.** Les parts de sentiment sont des fractions dans `[0,1]`, pas des pourcentages entiers ; `model_version` est toujours présent ; `generated_at` permet de distinguer une donnée fraîche d'une donnée figée.

---

## 7. Le jeu de 20 cas de test

Ces vingt cas sont **conçus** ici. Ils ne sont pas exécutés à la date de ce document : la colonne « résultat » sera remplie à l'exécution, sans anticipation. Un cas non exécuté s'écrit « non exécuté », jamais « réussi ».

| # | Catégorie | Entrée | Comportement attendu | Résultat |
| :-: | :-- | :-- | :-- | :-- |
| C1 | Collecte | CSV de 500 lignes valides | 500 lignes en base, 0 doublon, rapport d'import | à exécuter |
| C2 | Collecte | Réimport du même CSV | 0 nouvelle ligne, 500 doublons détectés | à exécuter |
| C3 | Collecte | CSV de 500 lignes dont 12 invalides | 488 lignes retenues, 12 rejetées et listées | à exécuter |
| C4 | Collecte | Vidéo YouTube publique, 1 page | Au moins 90 commentaires, `source_id` renseigné, quota mesuré | à exécuter |
| C5 | Collecte | Réponse d'API en erreur de quota | Lot en échec, message explicite, aucune donnée partielle marquée complète | à exécuter |
| C6 | Collecte | Relance après échec | Lot réussi, 0 doublon | à exécuter |
| N1 | Normalisation | `ماشي زوين` | Négation conservée, texte non altéré sémantiquement | à exécuter |
| N2 | Normalisation | `😂😂😂 !!!!` | Emojis et intensité conservés, pas de suppression | à exécuter |
| N3 | Normalisation | Texte avec URL et mention | URL et mention retirées, texte restant non vide | à exécuter |
| N4 | Normalisation | Texte vide après nettoyage | Ligne marquée, exclue des métriques, aucun échec de lot | à exécuter |
| L1 | Langue | Message en arabe | Script `arabic`, langue `ar` | à exécuter |
| L2 | Langue | `l'arbitre m3ndoch niveau` | Script `latin`, langue `ar` ou `mixed`, aucune perte | à exécuter |
| L3 | Langue | Message arabe + français | Langue `mixed`, les deux segments conservés | à exécuter |
| S1 | Sentiment | 100 textes variés | 100 prédictions, score dans `[0,1]`, `model_version` présent | à exécuter |
| S2 | Sentiment | Modèle avancé indisponible | Repli sur baseline, lot marqué dégradé, aucune prédiction vide | à exécuter |
| T1 | Sujets | Commentaire sur l'arbitrage | Thème `arbitrage` | à exécuter |
| T2 | Sujets | Commentaire hors sujet football | Thème `autre`, jamais vide | à exécuter |
| P1 | Pics | Série de volumes avec un pic injecté | Pic détecté à ±1 fenêtre, sujet associé présent | à exécuter |
| A1 | Agent | Question métier sur 200 commentaires | Réponse avec au moins deux outils appelés et deux citations réelles | à exécuter |
| A2 | Agent | Question hors périmètre ou volume insuffisant | Abstention motivée avec code stable | à exécuter |

**Contrôles d'acceptation complémentaires** (hors jeu de 20, car ils ne testent pas une fonction mais un contrat de service) :

| # | Contrôle | Attendu |
| :-: | :-- | :-- |
| AC1 | `GET /health` | 200, version et `model_version` présents |
| AC2 | `GET /events/{id}/metrics` sur un événement sans données | 200 avec volume à 0, pas d'erreur 500 |
| AC3 | Parcours reproductible depuis un clone | Import, démarrage et tableau de bord alimenté en 15 minutes |

---

## 8. Protocole de mesure

### 8.1 Ce qui est mesuré, sur quoi, et avec quelle preuve

| Mesure | Dataset | Protocole | Seuil cible | Valeur mesurée |
| :-- | :-- | :-- | :-- | :-- |
| Macro-F1 sentiment (baseline) | Test darija officiel | Trois graines, moyenne et intervalle bootstrap | ≥ 0,50 (cible 0,55) | à mesurer |
| Macro-F1 sentiment (modèle retenu) | Même test | Mêmes splits, même prétraitement | ≥ 0,60 (cible 0,65) | à mesurer |
| Gain vs baseline | Même test | Comparaison appariée, intervalle à 95 % | ≥ +2 points (cible +4) | à mesurer |
| Macro-F1 corpus football | Test par match tenu à l'écart | Aucun match du test dans l'entraînement | ≥ 0,55 (cible 0,65) | à mesurer |
| Rappel des pics | Chronologie de match annotée | Pics injectés et pics survenus | ≥ 70 % | à mesurer |
| Fausses alertes | Même chronologie | Comptage par heure de match | ≤ 2 par heure | à mesurer |
| Latence d'inférence | 100 commentaires courts | Dix lots, temps au 95ᵉ centile | ≤ 5 s par lot | à mesurer |
| Latence API | Jeu de 50 000 commentaires | Requêtes d'agrégats, 95ᵉ centile | < 500 ms | à mesurer |
| Fraîcheur | Collecte réelle | Horodatage source vs affichage | ≤ 60 s par lot | à mesurer |
| Abstentions correctes | 10 questions de recette | Revue manuelle des réponses | 10/10 motivées | à mesurer |

### 8.2 Règles de mesure

1. **Toute valeur publiée porte quatre informations** : la date, le dataset, la version du modèle et la commande exécutée. Sans les quatre, la valeur n'est pas publiable.
2. **Aucune valeur estimée n'est présentée comme mesurée.** Si la mesure n'a pas été faite, la cellule dit « à mesurer ».
3. **Le test n'est jamais utilisé pour choisir un modèle.** Le choix se fait sur le jeu de développement ; le test sert à publier un résultat, une fois.
4. **Les intervalles de confiance sont obligatoires** sur les métriques principales : une différence de deux points sans intervalle n'est pas un gain, c'est un bruit possible.
5. **Les résultats dégradés sont publiés aussi.** Un repli sur la baseline est un résultat, pas un incident à cacher.

---

## 9. Analyse des trois échecs

Cette section est un **gabarit**. Elle ne peut pas être remplie avant la première mesure : inventer trois échecs serait exactement ce que le projet interdit. Les trois lignes seront renseignées après l'exécution du jeu de 20 cas et de la première mesure.

| # | Échec observé | Symptôme mesurable | Cause probable | Correctif proposé | Décision |
| :-: | :-- | :-- | :-- | :-- | :-- |
| E1 | à remplir | à remplir | à remplir | à remplir | à remplir |
| E2 | à remplir | à remplir | à remplir | à remplir | à remplir |
| E3 | à remplir | à remplir | à remplir | à remplir | à remplir |

**Catégories d'échecs attendues**, pour orienter l'analyse sans la préjuger : ironie non détectée, négation darija mal traitée, code-switching mal segmenté, texte trop court, ambiguïté d'annotation, doublon non détecté, pic confondu avec une hausse normale, abstention trop prudente ou trop laxiste.

**Règle d'analyse.** Un échec analysé doit dire *pourquoi* il se produit, pas seulement *qu'il* se produit. « Le modèle s'est trompé » n'est pas une analyse ; « la négation en darija est portée par un suffixe que la tokenisation coupe » en est une.

---

## 10. Intégration continue, conteneurisation et reproductibilité

| Élément | Attendu au L2 | État à la date de ce document |
| :-- | :-- | :-- |
| Tests automatisés | Suite `pytest` exécutable, 20 cas couverts | Non écrits |
| Intégration continue | Verte sur la branche principale | Non configurée |
| Conteneurisation | Une image qui se construit et démarre | Non écrite |
| Reproductibilité | Clone → installation → import → tableau de bord en 15 minutes | Non vérifiée |
| Versions figées | Dépendances épinglées, version de Python documentée | Non figées |

**Constat à assumer dans le rapport.** À la date du 03/12/2026, le dépôt contient 22 fichiers suivis, 5 commits, sept paquets Python réduits à des fichiers d'initialisation, aucune ligne de logique métier et aucun test. Le L2 n'est donc pas « presque terminé » : il est à construire, et ce document est le plan de cette construction.

**Contrainte d'environnement, tranchée le 03/12/2026.** L'environnement local utilise Python 3.14.4, et PySpark 4.3.0 le supporte officiellement (Python 3.11 à 3.14 ; l'image Docker officielle Spark 4.3 tourne elle-même en Python 3.14). La version est donc conservée : aucune installation et aucun changement de version (DEC-031, voir `12_VISION_DIVISION_CONFORMITE.md` §4.1). Le repli reste écrit : si une bibliothèque refuse 3.14, elle s'exécute dans le profil Docker, pas dans l'environnement local.

---

## 11. Définition de « terminé » pour le L2

Le L2 est terminé quand **toutes** les cases suivantes sont cochées, avec une preuve datée :

- [ ] Un clone neuf s'installe et démarre selon la procédure écrite.
- [ ] Un corpus de démonstration se charge en une commande.
- [ ] Une collecte YouTube réelle a produit au moins une page de commentaires.
- [ ] Le texte brut et le texte normalisé coexistent sur 100 % des lignes.
- [ ] Le sentiment est prédit avec un score et une version de modèle.
- [ ] Les entités et les hashtags sont extraits et consultables.
- [ ] Les sujets et les mots-clés sont exposés par l'API.
- [ ] Les fenêtres et au moins un pic sont détectés et affichés.
- [ ] L'agent répond avec au moins deux outils réels et des citations.
- [ ] L'agent s'abstient correctement sur les cas prévus.
- [ ] `/health` et un endpoint métier répondent.
- [ ] Le jeu de 20 cas est exécuté, avec un résultat par cas.
- [ ] Un premier score est mesuré, daté, avec dataset, version et commande.
- [ ] Trois échecs sont analysés avec leur cause probable.
- [ ] La suite de tests passe et l'intégration continue est verte.
- [ ] L'image de conteneur se construit et démarre.
- [ ] La démonstration est reproductible en 15 minutes.
- [ ] Aucune métrique inventée ne figure dans les documents.

---

## 12. Scénario de démonstration

Le détail pas à pas est dans `10_DEMO_RUNBOOK.md`. Le récit, en sept minutes :

| Minute | Ce qui est montré | Ce qui est dit |
| :-- | :-- | :-- |
| 0–1 | Le dépôt, la structure, le document de référence | « Mioevents mesure les réactions du public à un match, pas le résultat du match. » |
| 1–2 | Création de l'événement et des entités | « Un événement, ses équipes, ses joueurs, ses hashtags. » |
| 2–3 | Collecte réelle d'une page YouTube | « Une collecte réelle, avec son lot, son volume et son empreinte. » |
| 3–4 | Normalisation et identification de langue | « Le brut est conservé : la darija et l'arabizi sont traités comme des textes, pas comme du bruit. » |
| 4–5 | Sentiment, sujets, mots-clés | « Trois classes, un score, des thèmes football. » |
| 5–6 | Chronologie, pic, alerte et extraits | « Voilà le moment où la conversation a explosé, et sur quoi. » |
| 6–7 | Question à l'agent, puis score mesuré et trois échecs | « L'agent cite ses sources ou s'abstient. Voici la mesure, et voici ce qui ne marche pas encore. » |

**Deux règles de démonstration.** Aucune slide ne présente un chiffre qui n'est pas dans un fichier de métriques daté. Et si la collecte en direct échoue, on bascule sur le corpus importé en annonçant clairement le basculement, sans le masquer.

---

## 13. Risques spécifiques au L2

| # | Risque | Effet sur le L2 | Réponse |
| :- | :-- | :-- | :-- |
| M1 | Quota YouTube épuisé avant la démonstration | Pas de collecte réelle | Collecter tôt, sur une seule vidéo, et garder une page de réserve |
| M2 | Modèle avancé impossible à installer | Pas de modèle retenu | Publier la baseline comme résultat principal, avec la limite écrite |
| M3 | Corpus football trop petit | Mesure non significative | Réduire la prétention : publier la mesure darija et la robustesse, pas un chiffre inventé |
| M4 | Annotation en retard | Pas de test par match | Utiliser un test officiel et assumer l'absence de test football, en le documentant |
| M5 | Agent trop bavard | Réponses non appuyées | Garde-fous du §5.4 et revue manuelle des dix questions |
| M6 | Planning de dix journées trop dense | L2 incomplet | Prioriser le parcours réel et la mesure, reporter le reste (voir `08_ROADMAP.md`) |
| M7 | Environnement Python inadapté | Installation bloquée en fin de parcours | Trancher la version avant J2, pas après J6 |

---

## 14. Décisions en attente d'approbation

| ID | Question | Qui valide |
| :-- | :-- | :-- |
| DEC-005 | L'agent fait-il partie du périmètre du L2, oui ou non ? | Encadrant |
| DEC-009 | Le seuil d'abstention à 20 commentaires est-il acceptable ? | Encadrant |
| DEC-020 | Le calendrier J1–J10 (04/12 → 17/12) est-il tenable ? | Encadrant et binôme |
| DEC-022 | La priorité de la mesure est-elle le test darija officiel avant le test football ? | Encadrant |
| DEC-023 | Le repli sur la baseline est-il un résultat acceptable pour le L2 ? | Encadrant |
| DEC-024 | La démonstration peut-elle basculer sur le corpus importé en cas d'échec de collecte ? | Encadrant |
