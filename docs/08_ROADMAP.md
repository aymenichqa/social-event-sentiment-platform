# 08 — Planning et jalons de Mioevents

**Projet :** Mioevents
**Document :** 08_ROADMAP
**Version :** 1.0 — proposition de référence
**Date :** 03/12/2026
**Rédaction :** Ihssane Moutchou, Aymen Ichqarrane
**Encadrant :** Larhlimi Abderrahim — **Établissement :** EMSI
**Statut :** proposition à valider (voir §13)

---

## 0. Révision du 03/12/2026 — le module Big Data est dû le 13/12

Le module Processus Décisionnel Big Data a une **remise le 13/12/2026**, et non le 01/01/2027. Le calendrier change donc d'ordre : le Big Data passe devant jusqu'au 13/12, le PFA prend le relais du 14 au 17/12.

| Période | Priorité | Ce qui est produit |
| :-- | :-- | :-- |
| **04 → 13/12** | Big Data | Fiche soumise, preuve CDC, Bronze, Silver, Gold, MLlib, Airflow, Superset et Grafana, rapport, support, démonstration |
| **14 → 17/12** | PFA | API, page, 20 cas, mesures, démonstration L2, rapport |

**Deux règles qui rendent ce calendrier tenable.**

1. **Un seul chemin de données, une seule chaîne.** Les mêmes données, le même modèle et les mêmes métriques servent aux deux modules : pas de deuxième projet.
2. **On coupe le périmètre, pas les preuves.** Trois indicateurs, un DAG, un modèle MLlib, deux tableaux de bord. Ce qui n'est pas fait est écrit comme extension, jamais annoncé comme fait.

**Ce qui sort du chemin critique.** L'agent du PFA (REQ-F-40 à F-47) n'est pas nécessaire à la remise du 13/12 ; il revient le 15/12 si les 20 cas sont prêts. Un transformeur reste hors périmètre. Aucune brique n'est annoncée sans avoir tourné.

**La fiche de proposition reste un verrou.** Le CDC interdit tout développement avant sa validation (DEC-021). Elle est rédigée et envoyée le 04/12 avec la méthode de volumétrie et la mention « valeur mesurée le 07/12 » ; si l'enseignant exige le chiffre avant de valider, le comptage du 07/12 devient la première priorité et la chaîne démarre le 07/12 au soir.

### Le détail des dix jours

| Jour | Date | Big Data | PFA (en parallèle, si le temps le permet) |
| :-: | :-- | :-- | :-- |
| J1 | 04/12 | Fiche rédigée et envoyée ; Docker : PostgreSQL, Kafka, Debezium | Base installable (faite) ; premier commit d'Ihssane |
| J2 | 05/12 | Schéma, jeu de démonstration, preuve CDC : une ligne insérée arrive dans Kafka | — |
| J3 | 06/12 | Normalisation, baseline TF-IDF, tests ; écriture de Bronze | Premier score daté |
| J4 | 07/12 | Comptage de volumétrie, fiche complétée ; Silver et Great Expectations | — |
| J5 | 08/12 | Gold : cube Spark SQL, trois indicateurs | — |
| J6 | 09/12 | MLlib et MLflow : features, modèle, métriques | — |
| J7 | 10/12 | Airflow : un DAG de l'ingestion à Gold | — |
| J8 | 11/12 | Superset, Grafana, catalogue, purge RGPD | — |
| J9 | 12/12 | Rapport, support, répétition, fiches de contribution | — |
| J10 | 13/12 | Démonstration finale et remise | — |
| J11 | 14/12 | — | Baseline réutilisée ; API `/health`, `/metrics`, `/timeseries` |
| J12 | 15/12 | — | Page, 20 cas, agent si les cas sont prêts |
| J13 | 16/12 | — | Mesures, trois échecs, rapport L2 |
| J14 | 17/12 | — | Démonstration et remise du PFA |

**Le point de non-retour.** Si la preuve CDC (J2) n'est pas obtenue le 05/12, on réduit la chaîne à Gold avec un seul indicateur et on l'écrit : un repli déclaré vaut mieux qu'une chaîne annoncée et absente.

---

## 1. Point de départ, daté

| Élément | État au 03/12/2026 |
| :-- | :-- |
| Fichiers suivis par Git | 22 |
| Commits | 5 |
| Lignes de logique métier | 0 |
| Tests | 2 tests de fumée (base du 03/12) |
| Documents de référence | 13 documents numérotés (00 à 12) + index |
| Python | 3.14.4 — **tranchée** le 03/12 (DEC-031) |
| Conteneurs | Version 29.9.3 présente |
| Java | Version 21 LTS présente |
| Traitement distribué local | Absent |
| Orchestrateur de traitements | Absent |
| Portail de qualité | Absent |
| Registre de modèles | Absent |

Deux lectures de ce tableau, et les deux sont vraies :

- **la lecture encourageante** : la structure du dépôt est propre, les frontières de domaines sont posées, les documents de cadrage existent, l'infrastructure de base est présente ;
- **la lecture honnête** : à dix journées de la fin de la deuxième semaine de travail, il n'y a ni code, ni test, ni mesure. Le L2 n'est pas « presque terminé » : il est à construire.

Le calendrier officiel des dix semaines place la semaine 5 du 27/11 au 03/12, et la semaine 6 à partir du 04/12. Autrement dit, **le travail de dix journées commence demain**, vendredi 4 décembre 2026.

---

## 2. Le calendrier de dix journées

Deux semaines de travail, cinq journées chacune. Les fins de semaine ne sont pas des journées d'ingénierie : elles servent à l'annotation, à la relecture et à la marge.

**Révision du 03/12 :** ce tableau décrit le **contenu** du PFA. Les dates effectives sont celles du §0 : Big Data jusqu'au 13/12, PFA du 14 au 17/12.

| Jour | Date | Objectif principal | Livrable de la journée | Critère de sortie |
| :-: | :-- | :-- | :-- | :-- |
| **J1** | ven. 04/12 | Cadrage et validation des documents | Documents 00 à 08 relus et corrigés | Statut écrit pour DEC-001 à DEC-008 : tranchée, reportée ou en attente motivée |
| **J2** | lun. 07/12 | Audit et validation des données | Note de validation des sources et des licences | Chaque source a un statut : utilisable, restreinte, exclue |
| **J3** | mar. 08/12 | Environnement et structure exécutable | Version de Python tranchée, projet installable, premier test qui passe | `pytest` s'exécute et découvre au moins un test |
| **J4** | mer. 09/12 | Collecte réelle | Un lot réel de commentaires YouTube importé et stocké | Un lot réel visible en base, avec volume et empreinte |
| **J5** | jeu. 10/12 | Première baseline et premier jeu d'évaluation | Baseline entraînée, premier jeu de 20 cas rédigé | Une prédiction affichée, un premier score obtenu |
| **J6** | ven. 11/12 | Outils et agent | Agent qui appelle deux outils réels, avec garde-fous | Une question métier répond avec deux citations |
| **J7** | lun. 14/12 | API et interface | `/health` et un endpoint métier, page alimentée | Une page affiche volume, sentiment et un pic |
| **J8** | mar. 15/12 | Tests, intégration continue, conteneur | Suite de tests, intégration verte, image qui démarre | Les 20 cas sont exécutés ; l'intégration est verte |
| **J9** | mer. 16/12 | Mesures et analyse de trois échecs | Rapport de mesures daté et analyse d'échecs | Trois échecs analysés avec cause probable |
| **J10** | jeu. 17/12 | Démonstration et rapport L2 | Parcours reproductible et chapitre L2 | Démonstration de 15 minutes réussie deux fois de suite |

**Une remarque sur la densité.** Dix journées pour un MVP complet, c'est court. Le planning ci-dessous n'est donc pas un plan de confort : il suppose que chaque journée produit son livrable, et il prévoit explicitement ce qui tombe en cas de retard (§8).

---

## 3. Semaine 1, en détail

### J1 — Cadrage et validation documentaire

| Tâche | Responsable | Sortie |
| :-- | :-- | :-- |
| Relire les documents 00 à 06 et corriger les incohérences | Binôme | Version corrigée, datée |
| Trancher le nom et le dépôt (DEC-001) | Encadrant | Décision écrite |
| Consigner la base documentaire `docs/` (DEC-002, tranchée) | Encadrant | Décision écrite |
| Confirmer le calendrier de dix journées (DEC-007) | Encadrant | Décision écrite |
| Attribuer les deux rôles de portage (DEC-045) | Binôme | Attribution écrite |

**Piège à éviter le premier jour.** Passer la journée à améliorer la rédaction des documents. Le critère de sortie de J1 est une décision, pas un document plus beau.

### J2 — Audit et validation des données

| Tâche | Responsable | Sortie |
| :-- | :-- | :-- |
| Vérifier la licence du corpus d'entraînement principal | Porteur données | Statut écrit, avec la source |
| Vérifier les licences des corpus secondaires | Porteur données | Statut écrit : confirmée, non confirmée, exclue |
| Vérifier l'accès à l'API de collecte et le quota | Porteur données | Note d'accès datée |
| Vérifier la disponibilité des chronologies de match | Porteur données | Statut : disponible, à produire, absente |
| Compter les commentaires sur trois vidéos | Porteur données | Première mesure de volumétrie datée |

**Piège à éviter le deuxième jour.** Accepter une source « probablement libre » sans vérification. Une licence non vérifiée ne peut pas porter la métrique principale.

### J3 — Environnement

| Tâche | Responsable | Sortie |
| :-- | :-- | :-- |
| Consigner la version de Python (DEC-031) | Encadrant et binôme | 3.14.4 écrit, justifié par le support de PySpark 4.3.0 |
| Rendre le projet installable | Porteur service | Installation depuis un clone, documentée |
| Écrire les dépendances épinglées | Porteur service | Versions exactes, fichier versionné |
| Écrire le premier test qui échoue puis passe | Porteur service | Un test vert, affiché |
| Vérifier les secrets : fichier d'exemple sans valeur | Porteur service | Aucune clé dans le dépôt |

**Piège à éviter le troisième jour.** Installer les bibliothèques lourdes avant d'avoir tranché la version de Python. C'est l'erreur qui coûte une journée entière.

### J4 — Collecte réelle

| Tâche | Responsable | Sortie |
| :-- | :-- | :-- |
| Écrire le connecteur de fichier CSV | Porteur données | Import de 500 lignes |
| Écrire le connecteur de collecte réelle | Porteur données | Une page de commentaires récupérée |
| Dédupliquer par empreinte | Porteur données | Réimport : zéro doublon |
| Journaliser les erreurs et permettre la relance | Porteur données | Un lot en échec, puis réussi |
| Stocker le brut et le normalisé | Porteur données | Les deux colonnes sur 100 % des lignes |

**Piège à éviter le quatrième jour.** Écrire la collecte directement contre l'API, sans interface de connecteur. Le jour où le quota tombe, il n'y a plus de chemin de secours.

### J5 — Première baseline, premier jeu d'évaluation

| Tâche | Responsable | Sortie |
| :-- | :-- | :-- |
| Entraîner la baseline sur le corpus d'entraînement | Porteur données | Modèle entraîné, version datée |
| Évaluer sur le test officiel | Porteur données | Macro-F1 avec intervalle |
| Écrire les 20 cas de test | Binôme | Tableau des 20 cas |
| Exécuter les cinq premiers cas | Porteur service | Résultats partiels, honnêtement datés |
| Afficher une prédiction dans une page minimale | Porteur service | Page alimentée, capture datée |

**Fin de la première semaine :** un lot réel collecté, une baseline mesurée, un premier score daté. Si ce n'est pas le cas, le plan de repli du §8 s'applique **le vendredi soir**, pas le mardi suivant.

---

## 4. Semaine 2, en détail

### J6 — Outils et agent

| Tâche | Responsable | Sortie |
| :-- | :-- | :-- |
| Exposer deux outils réels à l'agent | Porteur service | Contrats d'outils écrits |
| Écrire les garde-fous et l'abstention | Binôme | Règles écrites, cas prévus |
| Tester les dix questions de recette | Binôme | Dix réponses notées |
| Refuser une demande hors périmètre | Porteur service | Refus tracé |

### J7 — API et interface

| Tâche | Responsable | Sortie |
| :-- | :-- | :-- |
| Exposer `/health` avec version et modèle | Porteur service | Réponse JSON |
| Exposer un endpoint métier d'agrégats | Porteur service | Réponse JSON avec volume et polarité |
| Alimenter la page : volume, sentiment, pic | Porteur service | Page alimentée |
| Filtrer par période et par sujet | Porteur service | Filtre observable |

### J8 — Tests, intégration, conteneur

| Tâche | Responsable | Sortie |
| :-- | :-- | :-- |
| Exécuter les 20 cas | Binôme | Résultat par cas |
| Rendre l'intégration continue verte | Porteur service | Lien de l'exécution |
| Construire et démarrer l'image | Porteur service | Image qui démarre |
| Vérifier la reproductibilité depuis un clone | Binôme | Chronométrage en minutes |

### J9 — Mesures et analyse d'échecs

| Tâche | Responsable | Sortie |
| :-- | :-- | :-- |
| Mesurer la latence d'inférence et d'API | Porteur données | Valeurs avec protocole |
| Mesurer la détection de pics | Porteur données | Rappel et fausses alertes |
| Remplir le tableau de résultats | Porteur données | Valeurs datées, dataset et version |
| Analyser trois échecs | Binôme | Trois causes probables et correctifs |

### J10 — Démonstration et rapport L2

| Tâche | Responsable | Sortie |
| :-- | :-- | :-- |
| Rejouer la démonstration deux fois | Binôme | Deux exécutions réussies |
| Rédiger le chapitre L2 du rapport | Binôme | Chapitre daté |
| Vérifier qu'aucune métrique n'est inventée | Binôme | Revue croisée |
| Préparer la revue avec l'encadrant | Binôme | Créneaux et questions |

---

## 5. Le module Big Data, en parallèle

Le module Big Data est dû le **13/12/2026** : il passe devant jusqu'à cette date, et le PFA prend le relais du 14 au 17/12. Ses phases se répartissent sur ces dix jours.

| Phase | Quand | Ce qui est fait | Livrable | Sortie exigée par le CDC |
| :-- | :-- | :-- | :-- | :-- |
| **Fiche de proposition** | J1–J2 | Rédiger la fiche d'une page, compter la volumétrie sur trois vidéos | Fiche soumise et validée | Validation **avant** tout développement (§2) |
| **Environnement** | J3–J5 | Trancher Python, écrire le `docker-compose`, démarrer la chaîne | Note d'environnement datée | Faisabilité locale (§2) |
| **Ingestion et capture** | J5–J6 | Capture de changements et flux vers Bronze | Un lot réel en Bronze | Source en flux ou en CDC (§2) |
| **Silver et qualité** | J6–J7 | Contrôles Great Expectations, nettoyage, typage | Un lot conforme en Silver | Médaillon et qualité (§3) |
| **Gold et cube** | J7–J8 | Cube Spark SQL et features de fenêtre | Cube interrogeable | Cube analytique (§1) |
| **Modèle MLlib** | J8–J9 | Entraînement, évaluation, comparaison à la baseline | Métriques produites | Modèle Spark MLlib (§1, §2) |
| **Airflow et MLflow** | J9 | DAG complet et suivi des expériences | DAG et expériences tracées | Orchestration et MLOps (§1) |
| **Superset et Grafana** | J9–J10 | Trois indicateurs et monitoring | Tableau de bord et monitoring | Restitution (§1) |
| **Modèle de données commun** | J5–J7 | Vérifier la compatibilité avec le socle | `05_DATA_MODEL.md` validé | Cohérence des deux modules |
| **Gouvernance** | 11/12 | Catalogue, RGPD, rétention | Chapitre du rapport | Gouvernance (§1) |
| **Rapport et remise** | 12–13/12 | Rapport de 15 à 20 pages, support de 10 à 15 diapositives, fiche de contribution | Livrables 2 à 5 | Livrables finaux (§4) |

**Ce qui a changé dans ce planning.** Avant le CDC, la priorité du module était « mesurer la volumétrie et trancher les technologies ». Après le CDC, la première priorité est **la fiche de proposition validée**, parce qu'aucun développement n'est autorisé avant elle : c'est un verrou, pas une formalité.

**Règle de priorité.** Du 04 au 13/12, c'est le Big Data qui gagne ; du 14 au 17/12, c'est le PFA. Une journée ne se partage pas entre les deux : elle a un seul objectif.

---

## 6. Après le 17/12 : soutenance et consolidation

Les deux remises passées, les semaines suivantes servent aux corrections, à la soutenance et à la démonstration finale. Le calendrier officiel de soutenance n'est pas confirmé à la date de ce document : il sera ajouté ici dès qu'il sera connu. Aucune nouvelle fonctionnalité n'entre dans le périmètre après le 17/12 ; seules les corrections et la consolidation sont autorisées.

---

## 7. Chemin critique et dépendances

```mermaid
flowchart LR
    J3["J3 Environnement"] --> J4["J4 Collecte réelle"]
    J4 --> J5["J5 Baseline et score"]
    J5 --> J6["J6 Agent"]
    J5 --> J7["J7 API et page"]
    J6 --> J8["J8 Tests et conteneur"]
    J7 --> J8
    J8 --> J9["J9 Mesures"]
    J9 --> J10["J10 Démonstration"]
```

| Dépendance | Pourquoi elle est bloquante |
| :-- | :-- |
| Environnement avant collecte | Sans installation stable, aucun lot ne peut être stocké |
| Collecte avant baseline | Sans données réelles, la baseline mesure un corpus générique, pas le produit |
| Baseline avant mesure | Sans modèle, il n'y a pas de score à publier |
| API avant page | Sans endpoint, la page n'a rien à afficher |
| Tests avant démonstration | Une démonstration non testée n'est pas reproductible |

**Le chemin critique PFA reste celui-ci, mais il est comprimé sur le 14–17/12.** La marge de l'audit des données a disparu : tout retard sur la collecte ou la baseline se paie directement sur la démonstration.

---

## 8. Marge et plans de repli

| Si… | Alors… |
| :-- | :-- |
| L'environnement n'est pas stable à la fin de J3 | Réduire les dépendances au strict nécessaire : baseline simple, pas de modèle avancé |
| La collecte réelle échoue à J4 | Basculer sur l'import CSV et le déclarer dans le rapport, sans le masquer |
| La baseline n'atteint pas le seuil minimal à J5 | Publier le résultat obtenu avec sa limite, et présenter le seuil comme non atteint |
| L'agent n'est pas prêt à J6 | Livrer l'API et le tableau de bord d'abord, l'agent en dernier, et l'écrire |
| Les 20 cas ne sont pas tous exécutés à J8 | Publier les cas exécutés, et marquer les autres « non exécutés » |
| L'image ne démarre pas à J8 | Documenter la procédure d'installation locale et l'écrire comme limite |
| La mesure n'est pas faite à J9 | Publier « à mesurer » et non une estimation |
| La démonstration échoue à J10 | Utiliser le corpus importé en annonçant le basculement |

**Une règle de repli.** Un repli se déclare. Un repli masqué est une faute. C'est vrai pour la collecte, pour le modèle, pour les tests et pour la démonstration.

**Marge disponible.** Les 5 et 6 décembre, et les 12 et 13 décembre, sont des fins de semaine : elles servent à l'annotation du corpus, à la relecture des documents et à la récupération d'un retard d'une demi-journée. Elles ne servent pas à développer une fonctionnalité nouvelle.

---

## 9. Rituels et gouvernance

| Rituel | Quand | Durée | Sortie |
| :-- | :-- | :-- | :-- |
| Point quotidien du binôme | Chaque matin de journée | 15 minutes | Trois tâches du jour, un blocage identifié |
| Revue de fin de journée | Chaque soir de journée | 10 minutes | Livrable du jour, statut, ce qui glisse |
| Revue hebdomadaire avec l'encadrant | Fin de semaine 1 et de semaine 2 | 30 minutes | Décisions validées, priorités ajustées |
| Journal des décisions | À chaque décision | 5 minutes | Entrée `DEC-xxx` avec statut et valideur |
| Revue croisée anti-métrique-inventée | Avant chaque remise | 30 minutes | Aucune valeur non mesurée dans le document |

---

## 10. Répartition des responsabilités

L'attribution nominative doit être confirmée (DEC-045). Les rôles, eux, sont fixés.

| Tâche | Encadrant | Porteur données et modèle | Porteur service et interface | Binôme |
| :-- | :-: | :-: | :-: | :-: |
| Valider le périmètre et les décisions | **A** | C | C | I |
| Documenter les sources et les licences | I | **A** | I | C |
| Trancher la version de Python | **A** | C | R | C |
| Écrire la collecte et la normalisation | I | **A** | C | I |
| Entraîner et évaluer la baseline | I | **A** | I | C |
| Écrire l'agent et les garde-fous | I | C | **A** | R |
| Écrire l'API et la page | I | I | **A** | C |
| Exécuter les 20 cas | I | C | C | **A** |
| Rendre l'intégration verte et l'image fonctionnelle | I | I | **A** | C |
| Mesurer les performances | I | **A** | C | C |
| Analyser les trois échecs | C | **A** | C | **A** |
| Démonstration et rapport L2 | C | C | C | **A** |
| Volumétrie et proposition Big Data | C | **A** | I | C |

Légende : **A** = responsable de l'action, **R** = réalise, **C** = consulté, **I** = informé.

---

## 11. Traçabilité livrable → exigence

| Journée | Livrable | Exigences couvertes |
| :-: | :-- | :-- |
| J1 | Documents validés, décisions | REQ-NF-18 |
| J2 | Note de validation des sources | REQ-NF-09, REQ-BD-01 |
| J3 | Projet installable, premier test | REQ-NF-10, REQ-NF-11 |
| J4 | Lot réel collecté | REQ-F-05, F-06, F-07, F-08, F-10 |
| J5 | Baseline et premier score, 20 cas rédigés | REQ-F-13, F-15, REQ-NF-11 |
| J6 | Agent avec deux outils | REQ-F-40 à F-47 |
| J7 | `/health` et endpoint métier, page | REQ-F-25 à F-28 |
| J8 | 20 cas exécutés, intégration verte, image | REQ-NF-11, NF-13, NF-15 |
| J9 | Mesures et trois échecs | REQ-NF-01, NF-02, NF-03, REQ-F-20, F-21 |
| J10 | Démonstration reproductible, rapport L2 | REQ-NF-10, REQ-NF-18 |

---

## 12. Risques de planning

| # | Risque | Effet | Réponse |
| :-: | :-- | :-- | :-- |
| P1 | Environnement instable en J3 | Tout le reste glisse | Trancher Python en J1, installer en J3, repli sur baseline seule |
| P2 | Quota de collecte épuisé | Pas de collecte réelle | Import CSV, collecte d'une seule page, déclaration explicite |
| P3 | Annotation du corpus en retard | Pas de test par match | Test officiel seulement, limite écrite |
| P4 | Agent trop long à écrire | J6 glisse sur J8 | Agent minimal : deux outils, une question type, abstention |
| P5 | Intégration continue non verte en J8 | Pas de preuve de tests | Exécution locale documentée, limite écrite |
| P6 | Mesure non faite en J9 | Rapport sans chiffre | Publier « à mesurer », jamais une estimation |
| P7 | Démonstration non reproductible | Perte de crédibilité | Deux exécutions complètes, dont une depuis un clone |
| P8 | Module Big Data oublié | Module non validé | Cadrage et faisabilité en J1–J4, avant le MVP |
| P9 | Documents non datés | Traçabilité faible | Date et version sur chaque document |
| P10 | Binôme déséquilibré | Retard sur un axe | Attribution écrite dès J1 (DEC-045) |

---

## 13. Décisions en attente d'approbation

| ID | Question | Qui valide |
| :-- | :-- | :-- |
| DEC-007 | Valider le calendrier de dix journées (04/12 → 17/12) | Encadrant |
| DEC-045 | Attribuer nominativement les deux rôles de portage | Binôme et encadrant |
| DEC-046 | Confirmer la priorité absolue du MVP L2 sur le module Big Data jusqu'au 17/12 | Encadrant |
| DEC-047 | Valider les fins de semaine comme temps d'annotation et de marge, et non de développement | Binôme |
| DEC-048 | Confirmer la date de la revue hebdomadaire avec l'encadrant | Encadrant |

**La question à poser dès le premier jour :** le calendrier de dix journées est-il tenable avec les disponibilités réelles du binôme pendant la période des examens ? Si la réponse est non, il faut réduire le périmètre du MVP **le 4 décembre**, pas le 16.
