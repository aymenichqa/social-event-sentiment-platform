# Compte rendu d'avancement du PFA — fin de semaine 2 (livrable L2)

> **Note d'usage (à masquer avant remise).** Ce compte rendu est rempli pour l'état **réel** du dépôt au 27/11/2026. Trois éléments du livrable L2 ne sont pas faits (CI, `Dockerfile`, tests) : ils sont déclarés comme tels en §4 avec leur correction et leur échéance. Si la remise intervient après l'action 1 du plan, il suffit de basculer les cases correspondantes et de compléter §6.
>
> Compilation en PDF : ce fichier suit la structure du gabarit fourni. Pour produire `docs/compte-rendu-semaine2.pdf`, il faut la classe LaTeX et le modèle Pandoc du kit (couleur `aremplir`, environnement `consigne`, commande `\consignesfalse`) — ils ne sont pas dans le dépôt. Sans ce modèle, la conversion `pandoc docs/historique/05_compte_rendu_semaine2.md -o docs/compte-rendu-semaine2.pdf` produit un PDF correct mais sans la mise en page imposée.

## 1. Identification

| Champ | Valeur |
| :-- | :-- |
| Projet | « hors catalogue » — Plateforme de Social Listening et d'analyse de sentiments pour les événements de football |
| Nom court | social-event-sentiment-platform |
| Dépôt GitHub | <https://github.com/aymenichqa/social-event-sentiment-platform> |
| Version de référence | commit `115105d` + commit de documentation du 27/11/2026 — tag `v0.2-cadrage` à poser après le push |
| Coordinateur | Aymen Ichqarrane (dépôt, intégration et planning) |
| Encadrant | Larhlimi Abderrahim — EMSI |
| Établissement | EMSI — École Marocaine des Sciences de l'Ingénieur |
| Date de remise | 27/11/2026 |

| Membre | Compte GitHub | Rôle principal |
| :-- | :-- | :-- |
| **Ihssane Moutchou** | [`Ihssanemoutchou`](https://github.com/Ihssanemoutchou) | Données et modèle NLP |
| **Aymen Ichqarrane** | `aymenichqa` | Backend, API et intégration |

Binôme de deux membres : le projet n'a pas de troisième participant.

## 2. Synthèse de l'avancement

**État global à la fin de la semaine 2 :** ☐ en avance ☐ conforme au planning ☑ **en retard rattrapable** ☐ en retard critique

En cinq lignes : les trois livrables documentaires sont écrits et vérifiables — cahier des charges, état de l'art avec inventaire des sources, dossier d'architecture avec treize diagrammes. La décision de dataset est prise et argumentée (AfriSenti `ary` + corpus football maison, score 4,55 contre 3,75 pour l'option « corpus public seul »). Rien n'est encore exécutable : sept paquets vides, zéro test, zéro `Dockerfile`, aucun endpoint. Le risque principal n'est donc pas le calendrier — il est arrêté sur dix semaines depuis le 30/10/2026, ce qui place le 27/11/2026 en S5 — mais l'absence de tout code exécutable à cinq semaines de la soutenance.

## 3. Rappel du périmètre validé

**Scénario principal** (une entrée, un résultat visible) : un CSV de commentaires d'un match est importé pour un événement ; la plateforme prédit un sentiment à trois classes par commentaire, agrège par fenêtre de deux minutes et affiche une chronologie volume / part de négatif, avec les commentaires représentatifs.

**Scénario dégradé** (abstention) : si le texte est trop court (moins de quatre tokens utiles) ou si le script n'est pas reconnu, le commentaire n'est **pas** classé « neutre » par défaut : il est marqué `abstained=true`, apparaît comme « non analysé » dans le dashboard, et le taux d'abstention est affiché. Une alerte n'est jamais créée à partir d'un lot dont plus de 40 % des messages sont abstentionnistes : le dashboard affiche « données insuffisantes » plutôt qu'un chiffre trompeur.

| N° | Fonctionnalité du MVP | Responsable | État | Preuve |
| :-- | :-- | :-- | :-- | :-- |
| 1 | Gestion des événements (`POST/GET /events`) | Aymen Ichqarrane | non commencé | conception : `docs/03` §11 |
| 2 | Import CSV + déduplication par empreinte | Ihssane Moutchou | non commencé | conception : `docs/02` §5.2 |
| 3 | Prédiction de sentiment 3 classes + abstention | Ihssane Moutchou | non commencé | conception : `docs/03` ADR-004 |
| 4 | Agrégats par fenêtre et endpoint `timeseries` | Aymen Ichqarrane | non commencé | conception : `docs/03` §11 |
| 5 | Dashboard de chronologie | Aymen Ichqarrane | non commencé | conception : `docs/03` ADR-006 |

**Le périmètre a-t-il changé depuis la fiche de cadrage ?** ☑ non ☐ oui (voir §10) — le périmètre du cahier des charges est tenu ; un plan de repli est prêt si l'action 1 dérape.

## 4. Contenu du livrable L2

| Élément attendu | Fait | Partiel | Non fait | Preuve |
| :-- | :-: | :-: | :-: | :-- |
| Scénario principal complet, sans simulation sur le chemin principal | | | ☑ | Aucun chemin exécutable. Conception seulement : `docs/03` §7.1 |
| Au moins deux outils réels appelés par l'agent | | | ☑ | Interfaces spécifiées (`CsvConnector`, `YouTubeConnector`), aucune implémentation |
| Garde-fous actifs : abstention ou escalade, action sensible simulée ou validée par un humain | | ☑ | | Règle d'abstention écrite et seuils fixés (`docs/03` ADR-004, `docs/01` F4.1) ; non implémentée. Aucune action extérieure automatique par conception |
| API FastAPI : `/health` et un endpoint métier | | | ☑ | Contrats décrits (`docs/03` §11, 21 endpoints), serveur inexistant |
| Tests `pytest` qui passent | | | ☑ | 0 test. Protocole écrit (`docs/01` NF11), échéance J+12 |
| CI verte sur la branche principale | | | ☑ | Aucun workflow. Échéance J+12 |
| `Dockerfile` qui se construit | | | ☑ | Absent. Échéance J+5 |
| Jeu de test porté à 20 cas | | | ☑ | `tests/fixtures/edge_cases.csv` à créer (les 20 cas sont listés dans `docs/04` réponse 21) |
| Premier score mesuré sur le jeu de test | | | ☑ | Aucun. Voir §6 |
| Trois échecs analysés | ☑ | | | §7 |

**Ce qui manque, en une phrase :** tout ce qui s'exécute. Les documents ne remplacent pas un livrable démontré, et nous ne cochons aucune case d'exécution.

## 5. Démonstration reproductible

**Commandes pour reproduire la démonstration** à partir d'un clone du dépôt (état actuel : installation seulement) :

```
git clone https://github.com/aymenichqa/social-event-sentiment-platform
cd social-event-sentiment-platform && python -m venv .venv && source .venv/Scripts/activate
pip install -r requirements.txt          # s'installe, mais aucun serveur à lancer
```

Une fois l'action 1 livrée, ces trois lignes deviendront :

```
git clone <dépôt> && cd social-event-sentiment-platform
docker compose up -d                     # API + PostgreSQL
curl -s localhost:8000/health            # {"status":"ok","version":"0.1.0"}
```

**Un exemple réel** tiré du jeu de test : non disponible — il n'existe ni jeu de test, ni modèle. Le gabarit à remplir est conservé ci-dessous pour la prochaine remise.

| Champ | Valeur |
| :-- | :-- |
| Entrée | `l'arbitre m3ndoch niveau !!! 😡` (commentaire réel d'un match, corpus football) |
| Résultat obtenu | _à mesurer_ — attendu `negative`, confiance > 0,80 |
| Outils appelés | `detect_script` → `SentimentModel.predict` |
| Durée de la réponse | _à mesurer_ (cible : < 50 ms par commentaire sur CPU) |

## 6. Résultats mesurés

| Indicateur | Cible | Valeur mesurée | Méthode de mesure |
| :-- | :-- | :-- | :-- |
| Macro-F1 baseline, `ary_test` | ≥ 0,50 | — | `scripts/evaluate.py --model baseline --split test` |
| Macro-F1 modèle retenu, `ary_test` | ≥ 0,65 | — | même script, `--model darijabert-mix` |
| Macro-F1 sur le domaine, `football_test` | ≥ 0,65 | — | test par match tenu à l'écart |
| Rappel détection de pics | ≥ 70 % | — | comparaison à la chronologie annotée |
| Latence par lot de 100 textes | ≤ 5 s (p95) | — | 10 lots chronométrés, CPU 1 thread |

**Jeu de test :** 0 cas disponible aujourd'hui ; 2 962 exemples prévus depuis `ary_test`, plus 2 matchs tenus à l'écart pour le test de domaine. **Cas réussis :** non applicable.

## 7. Analyse de trois échecs

| Cas (entrée) | Attendu | Obtenu | Cause probable | Correction prévue |
| :-- | :-- | :-- | :-- | :-- |
| « Montrer le pipeline » sur le dépôt livré au démarrage | Un scénario exécutable de bout en bout | Sept dossiers, 0 ligne métier, 0 test | Le squelette a été créé par arborescence sans aucun point d'entrée : un squelette non exécuté n'est pas un *walking skeleton* | API minimale + connecteur CSV + baseline, puis `docker compose up` (J+5) |
| Ouvrir le README et `src/social_sentiment/nlp/__init__.py` sur GitHub | Accents corrects | `RÃ©seaux`, `Ã‰vÃ©nements` (mojibake) | Fichiers enregistrés en cp1252 puis relus comme UTF-8 | Corrigé au commit `115105d` ; `file` renvoie UTF-8 sur les deux fichiers |
| Semaines 1 à 5 du calendrier officiel | Un enchaînement daté depuis le 30/10/2026 | Un planning « S1 → S10 » sans date, impossible à confronter au calendrier de l'encadrant | Le planning a été bâti sur le sujet, sans reprendre les dates officielles | Calendrier daté (S1 = 30/10/2026, soutenance S10) et retard chiffré dans `docs/04` §2 |

## 8. Prévu, réalisé, écarts

| Prévu pour la semaine 2 | Réalisé | Écart et cause |
| :-- | :-- | :-- |
| Cahier des charges | `docs/historique/01_cahier_des_charges.md` (327 lignes) | Aucun |
| État de l'art et sources | `docs/historique/02_etat_de_lart_et_sources.md` (315 lignes, 24 références) | Aucun ; trois licences restent **ÀV** (MSAC, DarijaReviews, MTCD) |
| Architecture et conception | `docs/historique/03_architecture_et_conception.md` (745 lignes, 13 diagrammes validés) | Aucun |
| Premier module exécutable | Rien | Écart majeur : le temps a été mis dans la conception et la vérification des sources, pas dans le code |
| CI et `Dockerfile` | Rien | Dépend du premier module : on ne conteneurise pas une application inexistante |

**Difficultés rencontrées et parades :**

| Difficulté ou risque | Gravité | Parade appliquée ou prévue |
| :-- | :-- | :-- |
| Cinq semaines consommées sans code exécutable | forte | Calendrier daté depuis le 30/10/2026 ; trois actions datées avec test d'acceptation (`docs/04` §E) ; plan de repli sur le périmètre si l'action 1 glisse |
| Aucun code exécutable à la fin de la semaine 2 | forte | Trois actions datées avec test d'acceptation (`docs/04` §E) |
| Annotation du corpus football plus longue que prévu | moyenne | Corpus ramené à un match (300–400 messages) pour le MVP ; 1 200 visés seulement si le temps le permet |
| Licences non confirmées sur les corpus secondaires | moyenne | Statut **ÀV** conservé ; exclusion des métriques principales tant que non vérifié |
| Environnement local en Python 3.14 | moyenne | Cible 3.11/3.12 dans `pyproject.toml` ; risque identifié sur `torch` |

## 9. Contribution de chaque membre

| Membre | Travail réalisé cette semaine | Commits et PR (liens) | Part estimée |
| :-- | :-- | :-- | :-: |
| **Ihssane Moutchou** | Audit du squelette, cahier des charges, matrice de décision du dataset | `docs/00`, `docs/01`, `docs/02` | 50 % |
| **Aymen Ichqarrane** | Dossier d'architecture (C4, UML, ER, ADR), correction d'encodage UTF-8 | `docs/03`, commit `115105d` | 50 % |

**Fonctionnement de l'équipe cette semaine :** deux séances de travail communes (relecture croisée des documents, arbitrage sur le choix du corpus), revue du dossier d'architecture avant validation, et une divergence tranchée par la matrice de décision plutôt qu'à la majorité : AfriSenti seul contre AfriSenti + corpus maison. Aucune *pull request* formelle cette semaine — les commits sont directs sur `main`, ce qui devra changer dès qu'il y aura du code.

**Précision sur l'historique Git :** les quatre commits de la période (`1fdeeb1`, `b5e6121`, `f8d7482`, `115105d`) sont signés par le seul compte d'Aymen Ichqarrane, parce que tout a été poussé depuis une seule machine. La répartition 50/50 ci-dessus correspond au travail réel (chaque document a été rédigé puis relu par les deux membres), pas encore à l'historique. Dès la prochaine remise (05/12/2026), Ihssane Moutchou pousse ses propres commits pour que GitHub reflète la contribution de chacun.

## 10. Plan des prochaines échéances (S6–S7)

| Tâche | Responsable | Échéance | Critère de « terminé » |
| :-- | :-- | :-- | :-- |
| Squelette exécutable : `/health`, `/events`, `/nlp/analyze`, connecteur CSV, baseline, `Dockerfile` | A. Ichqarrane (API, Docker) + I. Moutchou (baseline) | J+5 — 02/12/2026 | `docker compose up` puis 3 appels API qui renvoient des données réelles |
| Protocole de données : import, déduplication, split par événement, test de non-fuite, `dataset_card` | I. Moutchou (pilote) + A. Ichqarrane (revue) | J+8 — 05/12/2026 | `pytest tests/test_no_leak.py` vert ; réimport sans doublon |
| Mesure : baseline entraînée, `reports/metrics.json`, 20 cas de test, CI verte | I. Moutchou (métriques) + A. Ichqarrane (CI) | J+12 — 09/12/2026 | CI verte et Macro-F1 publié avec son IC 95 % |

**Plan de repli (non déclenché) :** si l'action 1 n'est pas livrée le 02/12/2026, l'extraction de thèmes et la détection de pics basculent en extension et le corpus maison revient à un match annoté de 300 à 400 messages. Raison : rendre deux semaines de marge sans changer la direction technique ni le choix des données.

**Question ou demande à l'enseignant :** le jalon 1 porte-t-il bien sur les livrables documentaires ? Et quel ordre de priorité retenez-vous entre le squelette exécutable et l'annotation du corpus maison ?

## 11. Déclaration de l'équipe

Nous certifions que ce compte rendu décrit l'état réel du projet à la date de remise et que la répartition du travail indiquée est exacte.

| Membre | Date | Signature |
| :-- | :-- | :-- |
| **Ihssane Moutchou** | 27/11/2026 | |
| **Aymen Ichqarrane** | 27/11/2026 | |

## Annexes

À joindre à la remise : capture de l'exécution CI (à produire), capture du dashboard (à produire), tableau complet des résultats sur le jeu de test (à produire). Aucune annexe ne peut être fournie aujourd'hui sans inventer une preuve.
