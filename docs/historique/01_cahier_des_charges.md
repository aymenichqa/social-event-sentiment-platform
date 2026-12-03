# Cahier des charges — v1.0

**Projet :** Plateforme de Social Listening et d'analyse de sentiments pour les événements de football
**Version :** 1.0 — remplace `CDC_v0.1.md`
**Date :** 27/11/2026 — **Jalon :** Semaine 1 — Besoins et cahier des charges
**Étudiant(s) :** Ihssane Moutchou, Aymen Ichqarrane — **Encadrant :** Larhlimi Abderrahim — **Établissement :** EMSI

> Règle appliquée à tout ce document : **une exigence qui ne peut pas être testée n'est pas une exigence.** Chaque exigence porte un identifiant, un critère de vérification et, quand c'est pertinent, une cible chiffrée.

---

## 1. Contexte et motivation

Un match de football de haut niveau génère des dizaines de milliers de commentaires en quelques heures : sur les *live chats* YouTube, sous les publications des clubs, dans les réactions aux résumés. Ces messages sont massivement **informels, multilingues et plurigraphiques** : arabe standard, darija marocaine en alphabet arabe, darija en arabizi (`l'arbitre m3ndoch niveau`), français, anglais, et surtout des mélanges.

Pour un community manager de club, un journaliste sportif ou un analyste de fédération, l'information utile existe dans ce flux mais reste inaccessible : lire 20 000 commentaires est impossible, les outils de Social Listening commerciaux sont chers, orientés grands comptes, et **mal outillés sur la darija et l'arabizi**. Les tableaux de bord existants comptent des mentions ; ils n'expliquent ni *de quoi* on parle, ni *pourquoi* le ton monte.

Le projet construit un outil qui répond à trois questions pendant et après un match :

1. **Quel est le climat** des réactions (positif / négatif / neutre) et comment évolue-t-il ?
2. **De quoi parle-t-on** (arbitrage, gardien, penalty, VAR, un joueur précis) ?
3. **À quel moment** la conversation explose-t-elle, et sur quel sujet ?

---

## 2. Problématique

| Question | Réponse retenue |
| :-- | :-- |
| **Qui** souffre du problème ? | Le community manager d'un club marocain (1 à 3 personnes par club) et le journaliste sportif qui couvre le match en direct. |
| **Quel problème, concrètement ?** | Après un match, ils doivent trier manuellement des milliers de commentaires multilingues pour savoir ce qui a fâché le public ; ils découvrent une polémique (arbitrage, VAR) plusieurs heures après le pic, quand il est trop tard pour réagir. |
| **Que font-ils aujourd'hui ?** | Lecture manuelle d'un échantillon, comptage à la main des commentaires négatifs visibles, sondages informels sur les réseaux. Insuffisant : non exhaustif, non mesurable, non comparable d'un match à l'autre, et impossible en darija/arabizi pour un outil générique. |
| **Que propose-t-on ?** | Une plateforme qui ingère les commentaires publics autorisés d'un match, les normalise (darija, arabizi, code-switching), prédit un sentiment à 3 classes, extrait les sujets, détecte les pics de conversation et les restitue dans un tableau de bord horodaté. |
| **Comment prouve-t-on que ça marche ?** | Macro-F1 sur un jeu de test tenu à l'écart (dont un match entier jamais vu à l'entraînement), comparaison à une baseline TF-IDF + régression logistique, et détection de pics évaluée par précision sur une chronologie de match annotée. |

**Énoncé de problématique (une phrase).**
> Les clubs et médias sportifs marocains ne disposent d'aucun outil capable de mesurer et d'expliquer, en darija et en arabizi, l'évolution du sentiment du public pendant un match ; ils réagissent donc aux crises de réputation après coup, sans mesure ni traçabilité.

---

## 3. Objectifs vérifiables

| # | Objectif | Indicateur de réussite | Échéance |
| :-- | :-- | :-- | :-- |
| O1 | Constituer un corpus de football multilingue annoté | ≥ 1 200 commentaires annotés, κ de Cohen ≥ 0,60 entre annotateurs | S4–S6 |
| O2 | Classifier le sentiment en 3 classes | Macro-F1 ≥ 0,55 (baseline) et ≥ 0,65 (modèle retenu) sur le test `ary` d'AfriSenti | S5 / S9 |
| O3 | Démontrer l'apport du modèle spécialisé | Gain ≥ +4 points de Macro-F1 vs baseline TF-IDF + SVM, IC bootstrap 95 % ne contenant pas 0 | S9 |
| O4 | Extraire les sujets et mots-clés | Top-10 des sujets pertinents sur ≥ 80 % des matchs évalués (jugement humain sur 50 commentaires par match) | S6 |
| O5 | Détecter les pics de conversation | ≥ 70 % de rappel sur les pics injectés/survenus, ≤ 2 fausses alertes par heure de match | S6–S7 |
| O6 | Restituer dans un dashboard | Parcours complet collecte → dashboard en ≤ 60 s par lot, démontré en soutenance | S7 |
| O7 | Garantir la reproductibilité | `docker compose up` + 2 commandes reproduisent les métriques du rapport à ±0,5 point | S10 |

---

## 4. Utilisateurs et scénarios

### Persona 1 — Salma, community manager (club de Botola)

- 27 ans, gère 4 réseaux pour un club, poste 2 personnes.
- **Objectif :** savoir en fin de match si le ton a viré, et sur quel sujet, pour préparer le post de lendemain.
- **Frein actuel :** lit 200 commentaires au hasard, « au feeling ».
- **Scénario :** à la 70ᵉ minute, elle ouvre le dashboard, filtre sur « Arbitrage », voit 68 % de négatif et un pic à la 61ᵉ ; elle remonte le fil des commentaires représentatifs et prépare une réponse.

### Persona 2 — Yassine, journaliste sportif

- 34 ans, couvre le match en direct, publie un article dans l'heure.
- **Objectif :** identifier le fait de match qui a le plus fait réagir, chiffres à l'appui.
- **Scénario :** il trie les pics par intensité, compare deux matchs de la même équipe, exporte un tableau (sujet, volume, part de négatif) pour son article.

### Persona 3 — Nadia, analyste (fédération / direction sportive)

- 41 ans, produit un rapport mensuel sur la perception de l'équipe nationale.
- **Objectif :** comparer les matchs entre eux, suivre les joueurs les plus exposés négativement.
- **Scénario :** elle consulte le classement des joueurs les plus mentionnés, filtre par langue et par source, exporte les agrégats.

### Parcours cible (MVP)

```
Créer un événement (match, équipes, mots-clés, période)
   → lancer/planifier la collecte (ou importer un CSV)
   → le pipeline nettoie, identifie la langue, prédit le sentiment, extrait les sujets
   → le moteur de tendances calcule les fenêtres et détecte les pics
   → le dashboard affiche : volume, sentiment dans le temps, sujets, joueurs, alertes
   → l'utilisateur filtre, explore les commentaires représentatifs, exporte
```

---

## 5. Périmètre

### 5.1 Dans le périmètre (MVP)

| Élément | Précision |
| :-- | :-- |
| Un événement à la fois | Un match = un événement, avec ses équipes, joueurs et mots-clés |
| Une source réelle | YouTube (commentaires de vidéos publiques et/ou live chat), plus un import CSV de secours |
| Trois classes de sentiment | positif / négatif / neutre, avec score de confiance |
| Trois langues cibles | darija (arabe et arabizi), français, anglais, y compris messages mixtes |
| Extraction de sujets | dictionnaire football + TF-IDF n-grammes, regroupement par thème |
| Détection de pics | fenêtres temporelles, score d'anomalie, sujets associés |
| Dashboard web | React, filtres, séries temporelles, classements, détail des commentaires |
| API documentée | FastAPI + OpenAPI, endpoints de lecture et d'administration |
| Reproductibilité | Docker Compose, tests `pytest`, rapport de métriques généré |

### 5.2 Hors périmètre (assumé et argumenté)

| Élément exclu | Raison |
| :-- | :-- |
| Temps réel « dur » (< 5 s, streaming WebSocket permanent sur toutes les plateformes) | Coût d'ingénierie et quotas API disproportionnés pour 10 semaines ; le MVP vise une latence ≤ 60 s par lot |
| Instagram et TikTok en production | Accès restreint (permissions, validation d'application, API Research réservée aux chercheurs éligibles) ; connecteur simulé ou import uniquement |
| Collecte massive d'historique X/Twitter | Accès payant par usage, pas de budget étudiant ; source secondaire uniquement |
| Détection d'émotions fines (colère, joie, peur…) | Le sujet impose 3 classes de sentiment ; l'émotion est une extension |
| Prédiction du résultat d'un match | Hors sujet : l'outil mesure la perception, pas la performance sportive |
| Application mobile native | Le dashboard web responsive suffit |
| Authentification multi-utilisateurs complète (SSO, rôles fins) | MVP mono-utilisateur avec clé d'administration ; les rôles sont une extension |
| Annotation par des tiers rémunérés | Contrainte budgétaire : annotation par l'équipe projet, protocole documenté |
| Données privées, comptes fermés, scraping hors conditions d'utilisation | Interdit par les CGU et par la loi 09-08 (protection des données personnelles, Maroc) |

---

## 6. Exigences fonctionnelles

Priorisation **MoSCoW** : **D** = Doit, **S** = Devrait, **P** = Pourrait, **N** = Ne sera pas (ce cycle).

### F1 — Gestion des événements

| ID | User story | Prio | Vérification |
| :-- | :-- | :-- | :-- |
| F1.1 | En tant qu'analyste, je veux créer un événement (nom, date, équipes, compétition) afin de regrouper les analyses d'un match. | D | `POST /events` renvoie 201 et l'événement est relu par `GET /events/{id}` |
| F1.2 | Je veux associer des mots-clés et des entités (joueurs, équipes, hashtags) à un événement afin que l'extraction de sujets soit contextualisée. | D | 3 entités créées apparaissent dans `/events/{id}/entities` |
| F1.3 | Je veux définir la fenêtre d'analyse (début, fin, fuseau) afin de borner la collecte et les agrégats. | D | Un événement sans fenêtre est refusé (422) |
| F1.4 | Je veux archiver un événement afin de le retirer du dashboard sans perdre les données. | P | `DELETE` logique : l'événement disparaît des listes, les agrégats restent consultables par URL |

### F2 — Collecte des données

| ID | User story | Prio | Vérification |
| :-- | :-- | :-- | :-- |
| F2.1 | Je veux importer un fichier CSV de commentaires afin de travailler sans dépendre d'une API. | D | Import de 500 lignes → 500 lignes en base, 0 doublon |
| F2.2 | Je veux collecter les commentaires d'une vidéo YouTube publique afin d'alimenter un événement réel. | D | 1 page de 100 commentaires récupérée, `source_id` renseigné, quota consommé ≤ 2 unités |
| F2.3 | Je veux dédupliquer les messages (identifiant source + empreinte de texte) afin de ne pas fausser les volumes. | D | Réimport du même CSV → 0 nouvelle ligne |
| F2.4 | Je veux que les erreurs d'API (quota, 403, 5xx) soient journalisées et rejouables afin de ne pas perdre une collecte. | D | Panne simulée → job en statut `failed`, relance → `succeeded` |
| F2.5 | Je veux planifier une collecte répétée pendant le match. | S | Job planifié toutes les 2 min sur 10 min → ≥ 4 exécutions tracées |
| F2.6 | Je veux un connecteur live chat YouTube. | P | — (dépend du quota et de l'accès) |

### F3 — Prétraitement

| ID | User story | Prio | Vérification |
| :-- | :-- | :-- | :-- |
| F3.1 | Je veux conserver le texte brut et produire un texte normalisé afin de pouvoir auditer chaque transformation. | D | Les deux colonnes coexistent sur 100 % des lignes |
| F3.2 | Je veux normaliser sans détruire la négation, les emojis informatifs et les répétitions d'intensité. | D | Jeu de 20 cas (`ماشي زوين`, `😂😂😂`, `!!!!`) : 20/20 attendus |
| F3.3 | Je veux identifier la langue/le script (arabe, latin, mixte) afin d'orienter le modèle. | D | Précision ≥ 90 % sur 200 messages annotés manuellement |
| F3.4 | Je veux une normalisation arabizi documentée et réversible. | S | Table de correspondance versionnée ; le texte brut reste lisible |

### F4 — Analyse de sentiment

| ID | User story | Prio | Vérification |
| :-- | :-- | :-- | :-- |
| F4.1 | Je veux un sentiment à 3 classes avec un score de confiance par commentaire. | D | 100 commentaires → 100 prédictions, chaque score ∈ [0,1] |
| F4.2 | Je veux comparer les réactions entre équipes, joueurs et sujets. | D | Agrégat par entité disponible dans l'API et le dashboard |
| F4.3 | Je veux une baseline simple et un modèle avancé, tous deux évalués sur le même test. | D | Deux rapports de métriques comparables dans `reports/` |
| F4.4 | Je veux voir les commentaires représentatifs d'une classe (exemples les plus confiants). | S | 5 exemples par classe affichés |

### F5 — Sujets et mots-clés

| ID | User story | Prio | Vérification |
| :-- | :-- | :-- | :-- |
| F5.1 | Je veux le top des mots-clés d'un événement. | D | Top-20 avec fréquence et score, recalculable |
| F5.2 | Je veux regrouper les commentaires par thème football (arbitrage, gardien, attaque, défense, penalty, VAR, joueur, ambiance). | D | ≥ 80 % des commentaires classés dans un thème ou « autre » |
| F5.3 | Je veux le sentiment moyen par thème. | D | Table thème × sentiment exposée par l'API |
| F5.4 | Je veux un regroupement non supervisé (BERTopic) en complément. | P | — |

### F6 — Détection des moments marquants

| ID | User story | Prio | Vérification |
| :-- | :-- | :-- | :-- |
| F6.1 | Je veux un volume de commentaires par fenêtre de 2 minutes. | D | Série temporelle complète sur la durée de l'événement |
| F6.2 | Je veux détecter les fenêtres anormales (score robuste z / CUSUM). | D | ≥ 70 % de rappel, ≤ 2 fausses alertes / heure |
| F6.3 | Je veux connaître les sujets associés à un pic. | D | 3 sujets + 3 extraits par alerte |
| F6.4 | Je veux corréler un pic à un événement du match (but, carton, VAR) si la chronologie est fournie. | S | Import d'une chronologie CSV → correspondance ±2 min affichée |
| F6.5 | Je veux une alerte consultable (et non un envoi automatique de messages). | D | Liste `/alerts`, statut lu/non lu |

### F7 — Dashboard

| ID | User story | Prio | Vérification |
| :-- | :-- | :-- | :-- |
| F7.1 | Je veux voir le volume total, la répartition des sentiments et son évolution. | D | 3 visualisations alimentées par l'API |
| F7.2 | Je veux filtrer par événement, période, source, langue et thème. | D | Chaque filtre modifie les agrégats (test manuel documenté) |
| F7.3 | Je veux le classement des joueurs/équipes les plus mentionnés. | D | Top-10 avec volume et part de négatif |
| F7.4 | Je veux visualiser les pics et leurs sujets. | D | Chronologie avec marqueurs cliquables |
| F7.5 | Je veux exporter un tableau (CSV) des agrégats. | S | Fichier téléchargé, colonnes documentées |

### F8 — Administration et qualité

| ID | User story | Prio | Vérification |
| :-- | :-- | :-- | :-- |
| F8.1 | Je veux lancer un réentraînement et consulter les métriques produites. | S | Commande documentée → `reports/metrics.json` daté |
| F8.2 | Je veux un jeu de données de démonstration versionné (petit, synthétique). | D | `make demo` charge 500 messages et alimente le dashboard |
| F8.3 | Je veux purger les données d'un événement. | S | Suppression effective, agrégats recalculés |

---

## 7. Exigences non fonctionnelles

| ID | Catégorie | Exigence | Critère de vérification |
| :-- | :-- | :-- | :-- |
| NF1 | Performance — inférence | 100 commentaires courts traités en ≤ 5 s (CPU, sans GPU) | Mesure sur 10 lots, p95 chronométré dans le test d'intégration |
| NF2 | Performance — API | p95 < 500 ms sur les endpoints d'agrégats (jeu de 50 000 commentaires) | Test de charge simple (`hey`/`locust`), rapport |
| NF3 | Performance — fraîcheur | Latence collecte → affichage ≤ 60 s par lot | Horodatage source vs horodatage d'affichage |
| NF4 | Robustesse | Un lot contenant des lignes vides, doublons ou 10 000 caractères ne fait pas échouer le pipeline | Jeu de tests « cas limites » |
| NF5 | Sécurité — secrets | Aucune clé API dans le dépôt ; chargement par variables d'environnement | `git grep` sur les motifs de clés → 0 résultat |
| NF6 | Sécurité — API | Endpoints d'écriture protégés par clé d'administration ; CORS restreint à l'origine du frontend | Test : requête sans clé → 401 ; origine étrangère → 403 |
| NF7 | Sécurité — injection | Requêtes paramétrées uniquement ; validation stricte des entrées (Pydantic) | Revue de code + tests de validation |
| NF8 | Vie privée | Aucun nom d'utilisateur stocké en clair : identifiant d'auteur haché ; purge à 90 jours | Schéma de base + script de purge |
| NF9 | Conformité | Collecte limitée aux contenus publics et aux API autorisées ; CGU documentées par source | Table des sources et licences (doc 02) |
| NF10 | Reproductibilité | Environnement figé (versions épinglées), graines aléatoires fixées, splits versionnés | Deux exécutions → métriques identiques à ±0,5 point |
| NF11 | Testabilité | Couverture ≥ 60 % sur `preprocessing`, `nlp`, `alerts` ; tests d'intégration sur le parcours principal | `pytest --cov`, rapport |
| NF12 | Observabilité | Logs structurés (JSON) avec identifiant de corrélation par job ; métriques de comptage par étape | Inspection d'un job complet |
| NF13 | Portabilité | Démarrage en une commande sur Windows (Docker Desktop) et Linux | `docker compose up` documenté et testé |
| NF14 | Accessibilité | Dashboard utilisable au clavier, contraste ≥ 4,5:1, libellés ARIA sur les graphiques | Revue manuelle + `axe` sur 3 pages |
| NF15 | Maintenabilité | Lint (`ruff`) et typage (`mypy`) sans erreur bloquante en CI | CI verte |

---

## 8. Données

| Aspect | Décision (détaillée dans le document 02) |
| :-- | :-- |
| Corpus d'entraînement principal | AfriSenti / SemEval-2023 Task 12, sous-ensemble darija `ary` (5 584 / 1 216 / 2 962), licence CC-BY-4.0 |
| Adaptation au domaine | Corpus football annoté par l'équipe : 1 200 à 1 500 commentaires, 3 classes |
| Évaluation multilingue | UMSAB via `cardiffnlp/tweet_sentiment_multilingual` (AR/FR/EN, 3 classes) |
| Robustesse arabizi | `DarijaReviews` (851 avis) et échantillon arabizi du corpus maison |
| Données de collecte | YouTube Data API v3 (commentaires publics), import CSV pour le mode hors-ligne |
| Données synthétiques | Générées pour les démonstrations et les tests, clairement étiquetées `synthetic=true` |
| Interdit | Contenus privés, comptes fermés, scraping hors CGU, rediffusion de données brutes sous licence restrictive |

---

## 9. Contraintes

| Type | Contrainte |
| :-- | :-- |
| Temps | 10 semaines, jalons hebdomadaires |
| Équipe | 1 à 2 étudiants, disponibilité partielle |
| Calcul | Pas de GPU dédié : entraînement sur Google Colab (GPU gratuit) ou CPU pour la baseline ; inférence CPU en démonstration |
| Budget | 0 DH : uniquement des offres gratuites (YouTube quota standard, Colab, Hugging Face public) |
| Stack imposée | React (frontend), FastAPI (backend), Transformers (IA), PostgreSQL (stockage), Docker + pytest |
| Langues | Darija (arabe/arabizi), français, anglais, messages mixtes |
| Cadre légal | CGU des plateformes, loi 09-08 (données personnelles, Maroc), licence de chaque dataset |

---

## 10. Critères d'acceptation et évaluation

### 10.1 Protocole

1. **Séparation.** Découpage stratifié par classe ; le test du corpus football est constitué de **matchs entiers tenus à l'écart** (aucun chevauchement d'événement entre train et test).
2. **Baseline.** TF-IDF (uni + bigrammes) + régression logistique, et TF-IDF + SVM linéaire.
3. **Modèles comparés.** Baseline, DarijaBERT-mix, MARBERTv2, XLM-R-base (mêmes splits, même prétraitement, 3 graines).
4. **Métriques.** Macro-F1 (métrique principale), F1 par classe, précision, rappel, matrice de confusion, accuracy (secondaire).
5. **Incertitude.** IC à 95 % par bootstrap (1 000 rééchantillonnages) sur le Macro-F1.
6. **Analyse d'erreurs.** 50 erreurs catégorisées (ironie, négation, code-switching, texte trop court, ambiguïté d'annotation) avec exemples.
7. **Robustesse.** Évaluation séparée par script (arabe / latin) et par langue.

### 10.2 Seuils d'acceptation

| Élément | Seuil minimal | Cible |
| :-- | :-- | :-- |
| Macro-F1 baseline (`ary` test) | 0,50 | 0,55 |
| Macro-F1 modèle retenu (`ary` test) | 0,60 | 0,65 |
| Gain vs baseline | +2 pts | +4 pts |
| Macro-F1 corpus football (test par match) | 0,55 | 0,65 |
| Rappel détection de pics | 60 % | 70 % |
| Latence API agrégats | p95 < 800 ms | p95 < 500 ms |
| Couverture de tests (modules cœur) | 50 % | 60 % |

**Le projet est accepté si** : au moins un modèle atteint le seuil minimal sur `ary`, la comparaison est reproduite par une commande, le parcours de démonstration fonctionne de bout en bout, et l'analyse d'erreurs est documentée.

---

## 11. Risques et plans de repli

| # | Risque | Prob. | Impact | Mitigation / plan B |
| :-- | :-- | :-- | :-- | :-- |
| R1 | Quota ou accès API insuffisant (YouTube, X) | Moyenne | Élevé | Import CSV comme source de première classe ; connecteur YouTube testé tôt (S4) sur une seule vidéo |
| R2 | Corpus football trop petit ou annotation trop lente | Élevée | Élevé | Démarrer l'annotation en S4 ; viser 800 messages minimum ; sinon transfert depuis AfriSenti + rapport de limitation assumé |
| R3 | Darija/arabizi mal couverte par les modèles | Moyenne | Élevé | Comparer 3 familles de modèles ; dictionnaire de normalisation arabizi ; baseline solide |
| R4 | Dérive du sens des splits (fuite de données) | Faible | Élevé | Split par événement, déduplication par empreinte, vérification automatique d'absence de chevauchement |
| R5 | Ambiguïté d'annotation (κ < 0,60) | Moyenne | Moyen | Guide d'annotation, pré-annotation, arbitrage par un 3ᵉ annotateur, seuil de désaccord documenté |
| R6 | Machine insuffisante pour l'entraînement | Moyenne | Moyen | Colab GPU ; sinon modèles plus petits (`distilbert-multilingual`) et baseline comme résultat principal |
| R7 | Dérive du périmètre | Élevée | Moyen | Périmètre §5 verrouillé ; toute nouveauté passe en « extension » |
| R8 | Blocage juridique sur une source | Faible | Élevé | Aucune donnée brute versionnée ; sourcing documenté ; source de repli CSV/synthétique |
| R9 | Perte de données / de code | Faible | Moyen | Dépôt Git distant, commits hebdomadaires, données régénérables par script |

---

## 12. Planning et livrables

| Semaine | Activité | Livrable | Critère de validation | Statut |
| :-- | :-- | :-- | :-- | :-- |
| S1 — 30/10/2026 | Besoins et cahier des charges | `01_cahier_des_charges.md` | Périmètre et utilisateurs définis | ✅ |
| S2 — 06/11/2026 | État de l'art et sources de données | `02_etat_de_lart_et_sources.md` | Sources et contraintes documentées | ✅ |
| S3 — 13/11/2026 | Architecture et conception | `03_architecture_et_conception.md` | Architecture validée | ✅ |
| S4 — 20/11/2026 | Préparation des données et API | Pipeline initial, schéma de base, import CSV | Données reproductibles | À faire |
| S5 — 27/11/2026 | Implémentation baseline | Baseline + métriques | Métriques définies | À faire |
| S6 — 04/12/2026 | Modules métiers et IA | Sujets + détection de pics | Fonctions essentielles disponibles | À faire |
| S7 — 11/12/2026 | Intégration du MVP | Démonstration | Parcours de bout en bout | À faire |
| S8 — 18/12/2026 | Tests et sécurité | Rapport de tests | Défauts principaux corrigés | À faire |
| S9 — 25/12/2026 | Expérimentation et analyse | Résultats et figures | Comparaison à la baseline | À faire |
| S10 — 01/01/2027 | Rapport et soutenance | LaTeX, dépôt Git, diaporama | Démo et reproductibilité | À faire |

**Calendrier officiel :** dix semaines communiquées le 30/10/2026 — S1 ouverte le 30/10, S5 en cours au 27/11/2026, soutenance en S10 (semaine du 01/01/2027). Les semaines 4 et 5 sont en retard sur le code : aucune ligne métier n'est encore écrite.

**Livrables finaux :** cahier des charges (ce document), état de l'art et inventaire des sources, dossier d'architecture (C4/UML), dataset documenté + guide d'annotation, code versionné, README d'installation, tests, résultats reproductibles, rapport LaTeX, démonstration.

---

## 13. Glossaire

| Terme | Définition |
| :-- | :-- |
| **Darija** | Arabe dialectal marocain, oral, sans orthographe standardisée |
| **Arabizi** | Écriture de l'arabe en caractères latins et chiffres (`3`=ع, `7`=ح, `9`=ق, `5`=خ) |
| **Code-switching** | Mélange de langues dans un même message |
| **Macro-F1** | Moyenne non pondérée des F1 par classe : pénalise l'oubli des classes minoritaires |
| **Baseline** | Modèle de référence simple servant de point de comparaison |
| **Fine-tuning** | Réentraînement d'un modèle pré-entraîné sur une tâche et un corpus spécifiques |
| **Burst / pic** | Fenêtre temporelle où le volume de messages dépasse significativement la normale |
| **Walking skeleton** | Version minimale exécutable de bout en bout, volontairement imparfaite |
| **ADR** | Architecture Decision Record : trace écrite d'une décision technique et de ses raisons |
