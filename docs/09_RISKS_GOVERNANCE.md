# 09 — Risques et gouvernance de Mioevents

**Projet :** Mioevents
**Document :** 09_RISKS_GOVERNANCE
**Version :** 1.0 — proposition de référence
**Date :** 03/12/2026
**Rédaction :** Ihssane Moutchou, Aymen Ichqarrane
**Encadrant :** Larhlimi Abderrahim — **Établissement :** EMSI
**Statut :** proposition à valider (voir §7)

---

## 1. Comment lire le registre des risques

Un risque n'est utile que s'il a un **signal d'alerte** et une **réponse**. « Risque : retard » n'est pas un risque, c'est une inquiétude.

Chaque ligne porte :

- une **probabilité** (`F` faible, `M` moyenne, `É` élevée) ;
- un **impact** (`F` faible, `M` moyen, `É` élevé) ;
- un **signal d'alerte** observable, qui déclenche la réponse ;
- un **responsable** ;
- une **date de revue**.

---

## 2. Registre des risques — produit et données

| ID | Risque | Prob. | Impact | Signal d'alerte | Réponse | Resp. | Revue |
| :-- | :-- | :-: | :-: | :-- | :-- | :-- | :-- |
| R-01 | Quota de collecte épuisé avant la démonstration | M | É | Erreur de quota sur deux exécutions consécutives | Collecte d'une seule page, import CSV en secours, déclaration explicite | Porteur données | J4 et J9 |
| R-02 | Changement de contrat ou de disponibilité de l'API | M | É | Réponse d'erreur de version ou de champ manquant | Connecteur abstrait, tests de contrat, rejeu d'un fichier capturé | Porteur données | J4, puis chaque semaine |
| R-03 | Licence d'une source non confirmée | É | É | Aucune mention de licence sur la source primaire | Source classée « à confirmer », résultats en annexe seulement | Porteur données | J2, puis J9 |
| R-04 | Corpus football trop petit | É | M | Moins de 800 annotations à la fin de J7 | Test officiel comme métrique principale, limite écrite | Porteur données | J5 et J9 |
| R-05 | Accord inter-annotateurs sous le seuil | M | M | Accord inférieur à 0,60 sur un lot de 200 | Révision du guide, troisième annotateur, exclusion documentée | Binôme | J2, J6 |
| R-06 | Fuite entre entraînement et test | F | É | Intersection d'empreintes non vide | Contrôle automatique bloquant, recalcul des splits | Porteur données | J5, J9 |
| R-07 | Environnement Python inadapté aux bibliothèques du modèle | M | É | Échec d'installation d'une dépendance du modèle | Version tranchée le 03/12 : 3.14 conservé (PySpark 4.3 supporte 3.11 à 3.14) ; une bibliothèque bloquante s'exécute dans l'image Docker, repli sur baseline seule | Porteur service | J3 |
| R-08 | Pas de GPU disponible | É | M | Entraînement d'un modèle avancé impossible en une journée | Baseline comme résultat principal, modèle avancé en extension | Porteur données | J5 |
| R-09 | Volume collecté trop faible pour une mesure crédible | M | M | Moins de 1 000 commentaires analysés | Collecter sur plusieurs vidéos, publier avec intervalle large | Porteur données | J4 |
| R-10 | Volume trop élevé pour la machine de démonstration | F | M | Traitement d'un lot dépassant trente minutes | Réduire la fenêtre de démonstration, documenter la limite | Porteur données | J9 |

---

## 3. Registre des risques — modèle, agent et service

| ID | Risque | Prob. | Impact | Signal d'alerte | Réponse | Resp. | Revue |
| :-- | :-- | :-: | :-: | :-- | :-- | :-- | :-- |
| R-11 | Modèle sous le seuil minimal | M | É | Macro-F1 sous le seuil de l'objet évalué (0,50 pour la baseline, 0,60 pour le modèle retenu) | Publier le résultat obtenu, écrire le seuil non atteint, ne pas maquiller | Porteur données | J5, J9 |
| R-12 | L'agent invente une affirmation | M | É | Réponse sans citation vérifiable | Garde-fou bloquant, revue manuelle des dix questions | Binôme | J6 |
| R-13 | L'agent s'abstient à tort | M | M | Abstention sur une question avec données suffisantes | Seuil d'abstention revu, journal des abstentions | Binôme | J6 |
| R-14 | L'agent divulgue un identifiant d'auteur | F | É | Nom ou lien de profil dans une réponse | Filtre de sortie, test dédié, revue de 20 réponses | Porteur service | J6 |
| R-15 | La page affiche un chiffre non calculé | M | M | Valeur affichée sans fichier de métriques correspondant | Contrat d'API strict, revue croisée avant remise | Porteur service | J7, J10 |
| R-16 | Détection de pics trop sensible | M | M | Plus de deux fausses alertes par heure | Seuil relevé, publication des faux positifs | Porteur données | J9 |
| R-17 | L'image de conteneur ne démarre pas | M | M | Échec de démarrage sur une machine propre | Procédure locale documentée, écriture de la limite | Porteur service | J8 |
| R-18 | L'intégration continue reste rouge | M | M | Deux échecs consécutifs sur la branche principale | Réduire la portée du contrôle, corriger avant d'ajouter | Porteur service | J8 |

---

## 4. Registre des risques — projet, périmètre et conformité

| ID | Risque | Prob. | Impact | Signal d'alerte | Réponse | Resp. | Revue |
| :-- | :-- | :-: | :-: | :-- | :-- | :-- | :-- |
| R-19 | Dérive du périmètre | É | M | Une fonctionnalité non prévue apparaît dans une journée | Périmètre verrouillé, toute nouveauté en « extension » | Binôme | Chaque jour |
| R-20 | Divergence entre les deux cahiers des charges | É | É | Une exigence du module Big Data contredit le document d'architecture | Séparation en deux profils, décision écrite (DEC-006) | Encadrant | J1 |
| R-21 | Un seul auteur Git sur les commits | É | M | Historique à un seul auteur | Attribution écrite, commits par les deux comptes | Binôme | J1, J10 |
| R-22 | Documents non datés ou non versionnés | M | M | Un document sans date ni version | Règle de rédaction, revue avant remise | Binôme | J10 |
| R-23 | Métrique inventée dans un document | M | É | Un chiffre sans dataset, version ni commande | Revue croisée anti-métrique-inventée avant chaque remise | Binôme | J9, J10 |
| R-24 | Données personnelles stockées en clair | F | É | Un nom d'auteur dans une table ou un journal | Identifiant haché, revue de schéma, purge à 90 jours | Porteur données | J4, J9 |
| R-25 | Dépassement des conditions d'utilisation d'une plateforme | F | É | Collecte hors API officielle | Aucun contournement, sources officielles uniquement | Porteur données | J2 |
| R-26 | Planning trop dense | É | É | Une journée se termine sans son livrable | Plan de repli du document 08, réduction du périmètre le 4 décembre | Binôme | Chaque jour |
| R-27 | Module Big Data vide à la soutenance | M | É | Aucune phase du module n'a de livrable | Fiche de proposition et chaîne en J1–J10, avant le MVP | Binôme | J10 |
| R-28 | Le binôme porte les trois lots du CDC, dont le lot C | M | M | Le lot C n'a pas avancé à la fin de J9 | Lot C préparé tôt, périmètre réduit à un DAG et deux tableaux de bord si besoin | Binôme | J9 |
| R-29 | Aucune source en flux ou en CDC | É | É | Aucune capture de changements démontrée | Debezium sur la base de service, démontré en J6 | Porteur données | J6 |
| R-30 | Volume trop faible pour justifier le traitement distribué | M | É | Volumétrie mesurée sous la capacité d'un seul nœud | Démonstration justifiée par le CDC, limite écrite dans le rapport | Porteur données | J2 puis S9 |
| R-31 | Sujet proche d'un autre groupe | M | M | Un autre groupe présente un sujet de veille football | Déclaration écrite et accord préalable de l'enseignant | Binôme | Avant soumission de la fiche |
| R-32 | Catalogue et RGPD annoncés sans preuve | É | M | Aucune entrée de catalogue, aucune purge exécutée | `catalog_entries` et `purge_runs` alimentés, montrés en démonstration | Porteur service | S9 |

---

## 5. Gouvernance

### 5.1 Rôles

| Rôle | Responsabilité | Qui |
| :-- | :-- | :-- |
| **Décideur de périmètre** | Valide ce qui entre et ce qui sort du projet | Encadrant |
| **Décideur d'architecture** | Valide les décisions structurantes | Encadrant |
| **Porteur données et modèle** | Sources, normalisation, modèle, mesures | À confirmer (DEC-045) |
| **Porteur service et interface** | API, page, agent, intégration, conteneur | À confirmer (DEC-045) |
| **Binôme** | Exécution, démonstration, rapport | Les deux étudiants |

### 5.2 Règles de documentation

1. Chaque document porte un titre, un numéro, une version, une date, les auteurs et un statut.
2. Un document de référence ne remplace pas un document antérieur : il le complète, et l'ancien reste lisible.
3. Une affirmation forte est soit vérifiée dans le dépôt, soit marquée comme proposition.
4. Aucune mention d'outil interne de développement ou d'assistance ne figure dans un document du projet.
5. Une métrique porte toujours sa date, son dataset, sa version et sa commande.
6. Une décision porte toujours son identifiant, son statut et son valideur.

### 5.3 Portes de qualité

| Porte | Quand | Ce qui est vérifié | Si échec |
| :-- | :-- | :-- | :-- |
| **Q1 — Cadrage** | Fin de J1 | Périmètre, décisions de base, calendrier | Pas de développement tant que le périmètre n'est pas validé |
| **Q2 — Données** | Fin de J2 | Licences, accès, volumétrie commencée | Sources non confirmées exclues des métriques principales |
| **Q3 — Exécution** | Fin de J5 | Un lot réel, une baseline, un score | Repli du document 08 §8 |
| **Q4 — Service** | Fin de J8 | 20 cas exécutés, intégration verte, image | Publication des cas exécutés seulement |
| **Q5 — Mesure** | Fin de J9 | Valeurs datées, trois échecs analysés | Aucune valeur estimée publiée |
| **Q6 — Remise** | J10 | Parcours reproductible, documents datés | Report de la remise, pas de remise partielle non déclarée |

### 5.4 Définition de « terminé »

Reprise du document 02 §11 : le L2 est terminé quand toutes les cases sont cochées avec une preuve datée. Une case cochée sans preuve n'est pas cochée.

### 5.5 Escalade

| Situation | Qui décide | Délai |
| :-- | :-- | :-- |
| Une décision de périmètre est nécessaire | Encadrant | 24 heures |
| Une source est juridiquement douteuse | Encadrant | Avant toute collecte |
| Le planning n'est pas tenable | Encadrant et binôme | Le jour même |
| Un résultat est en dessous du seuil | Encadrant | Avant rédaction du rapport |
| Une contradiction entre les deux modules apparaît | Encadrant et enseignant du module | Avant la soutenance |

---

## 6. Conformité et éthique

| Sujet | Règle appliquée |
| :-- | :-- |
| Conditions des plateformes | API officielles uniquement ; conditions archivées par source |
| Redistribution | Aucun texte brut versionné ; identifiants, empreintes et agrégats seulement |
| Données personnelles | Loi 09-08 ; minimisation ; identifiant haché ; pas de profilage |
| Rétention | 90 jours pour le brut ; agrégats conservés ; script de purge |
| Biais | Corpus d'une population connectée ; mention explicite dans les limites |
| Mineurs | Aucune analyse individuelle, aucun ciblage |
| Publication | Aucune écriture vers une plateforme, aucune réponse automatique |
| Transparence | Version de modèle, dataset et date sur chaque chiffre publié |

**Une phrase à assumer en soutenance.** Mioevents ne dit pas « ce que pense le public ». Il dit « ce qu'ont écrit les personnes qui commentent, sur cette plateforme, dans cette langue, à cette heure ». La nuance n'est pas une précaution oratoire : c'est la définition de ce que l'outil mesure.

---

## 7. Journal des décisions

Statuts : **V** = validée, **T** = tranchée par le binôme (appliquée, réversible, confirmation de l'enseignant à recueillir), **P** = proposée, **O** = ouverte, **R** = reportée.

| ID | Décision | Statut | Valideur |
| :-- | :-- | :-: | :-- |
| DEC-001 | Renommer le dépôt en `mioevents` | O | Encadrant |
| DEC-002 | Base documentaire de référence unifiée sous `docs/`, anciens documents dans `docs/historique/` | T | Encadrant |
| DEC-003 | Source principale YouTube et import CSV de première classe | P | Encadrant |
| DEC-004 | Corpus d'entraînement principal et corpus football comme test final | P | Encadrant |
| DEC-005 | Inclure l'agent dans le périmètre du L2 | O | Encadrant |
| DEC-006 | Séparation en deux profils d'exécution avec socle commun | O | Encadrant et enseignant du module |
| DEC-007 | Calendrier de dix journées du 04/12 au 17/12 | O | Encadrant |
| DEC-008 | Répartition nominative sur le module Big Data | O | Encadrant |
| DEC-009 | Seuil d'abstention de l'agent à 20 commentaires | O | Encadrant |
| DEC-010 | Lambda retenu comme choix, avec son risque de duplication et son test de réconciliation | T | Enseignant du module |
| DEC-011 | Format du stockage historique | O | Encadrant |
| DEC-012 | Orchestrateur du profil Big Data | O | Encadrant |
| DEC-013 | Répartition entre tableau de bord produit et restitution décisionnelle | O | Encadrant |
| DEC-014 | Routage des sources : outil dédié ou scripts | O | Encadrant |
| DEC-015 | Tampon de flux : nécessaire ou prématuré | O | Encadrant |
| DEC-016 | Périmètre du traitement distribué et seuil de déclenchement | O | Encadrant |
| DEC-017 | Portail de qualité et caractère bloquant | O | Encadrant |
| DEC-018 | Registre de modèles : nécessaire ou fichiers datés | O | Encadrant |
| DEC-019 | Conservation des documents antérieurs sans réécriture | P | Encadrant |
| DEC-020 | Reprise du calendrier officiel de dix semaines | P | Encadrant |
| DEC-021 | Valider la fiche de proposition d'une page avant tout développement | O | Enseignant du module |
| DEC-022 | Métrique principale : test darija officiel avant test football | O | Encadrant |
| DEC-023 | Repli sur la baseline accepté comme résultat du L2 | O | Encadrant |
| DEC-024 | Bascule sur corpus importé en cas d'échec de collecte | O | Encadrant |
| DEC-025 | Collecte réelle avec quota standard, une vidéo par match | O | Encadrant |
| DEC-026 | Taille minimale du corpus football (800 ou 1 200) | O | Encadrant |
| DEC-027 | Usage secondaire des corpus à licence non confirmée | O | Encadrant |
| DEC-028 | Rétention de 90 jours pour les commentaires bruts | O | Encadrant |
| DEC-029 | Sort des commentaires de langue non couverte | O | Encadrant |
| DEC-030 | Seuil d'accord inter-annotateurs à 0,60 | O | Encadrant |
| DEC-031 | Version de Python : 3.14.4 conservé, supporté par PySpark 4.3.0 | T | Encadrant et binôme |
| DEC-032 | Modèle conceptuel commun aux deux modules | O | Encadrant |
| DEC-033 | Empreinte de contenu comme clé d'idempotence | P | Encadrant |
| DEC-034 | Rétention des agrégats | O | Encadrant |
| DEC-035 | Table des faits de match dans le MVP ou côté Big Data | O | Encadrant |
| DEC-036 | Règle d'écriture « historique puis projection » | P | Encadrant |
| DEC-037 | Version de Python avant toute migration | O | Encadrant et binôme |
| DEC-038 | Seuil d'acceptation de l'agent à 70/80 | O | Encadrant |
| DEC-039 | Nombre minimal de matchs du test football | O | Encadrant |
| DEC-040 | Dix questions de recette de l'agent comme jeu figé | O | Encadrant |
| DEC-041 | Publication obligatoire des faux positifs de détection | O | Encadrant |
| DEC-042 | Six décisions décisionnelles attendues par le module Big Data | O | Enseignant du module |
| DEC-043 | Périmètre de démonstration : un match ou plusieurs | O | Enseignant du module |
| DEC-044 | Priorité « doit » pour les exigences de l'agent | O | Encadrant |
| DEC-045 | Attribution nominative des deux rôles de portage | O | Encadrant |
| DEC-046 | Priorité : Big Data jusqu'au 13/12, puis PFA du 14 au 17/12 | T | Encadrant |
| DEC-047 | Fins de semaine comme temps d'annotation et de marge | O | Binôme |
| DEC-048 | Date de la revue hebdomadaire avec l'encadrant | O | Encadrant |
| DEC-049 | Corpus de démonstration de 500 messages comme jeu officiel | O | Encadrant |
| DEC-050 | Durée de démonstration de dix minutes, avec marge de cinq | O | Encadrant |
| DEC-051 | Présenter la démonstration hors ligne comme telle, sans la masquer | O | Encadrant |
| DEC-052 | Binôme confirmé par l'enseignant le 03/12/2026 ; trois lots répartis sur deux personnes | V | Enseignant du module |
| DEC-053 | Verser le CDC Big Data dans le dépôt pour le citer sans ambiguïté | O | Encadrant |
| DEC-054 | Capture de changements comme source en CDC : Debezium retenu, repli « boîte d'envoi » | T | Enseignant du module |
| DEC-055 | Trancher le catalogue de métadonnées | O | Enseignant du module |
| DEC-056 | Trancher le format du stockage historique | O | Enseignant du module |
| DEC-057 | Trancher la variante d'ingestion en flux | O | Enseignant du module |
| DEC-058 | Priorité révisée le 03/12 : Big Data dû le 13/12, PFA du 14 au 17/12 | T | Encadrant et enseignant du module |
| DEC-059 | Deux démonstrations distinctes : MVP pour le PFA, chaîne complète pour le Big Data | O | Encadrant et enseignant du module |
| DEC-060 | Toute étape simulée de la chaîne Big Data est annoncée comme simulée | O | Enseignant du module |

**Seule DEC-052 est marquée « validée » (V) à la date de ce document**, confirmée par l'enseignant le 03/12/2026. Trois décisions sont marquées « tranchée par le binôme » (T) le 03/12/2026 : elles sont appliquées, réversibles et documentées (DEC-031, DEC-010, DEC-054), en attente de confirmation technique. C'est volontaire : le journal doit refléter la réalité, et une décision validée sans discussion serait une fiction administrative.

---

## 8. Décisions en attente d'approbation

Trois décisions qui bloquaient le travail ont été tranchées le 03/12/2026 par le binôme (DEC-031, DEC-010, DEC-054 ; voir `12_VISION_DIVISION_CONFORMITE.md` §4). Les cinq décisions qui restent demandent une confirmation de l'encadrant :

| ID | Question | Pourquoi elle est bloquante | Qui valide |
| :-- | :-- | :-- | :-- |
| DEC-001 | Nom du dépôt | Toute la documentation et les liens en dépendent | Encadrant |
| DEC-006 | Deux profils ou architecture unique | Conditionne l'architecture et le module Big Data | Encadrant et enseignant du module |
| DEC-045 | Attribution des rôles | Conditionne le planning et l'historique Git | Encadrant |
| DEC-046 | Priorité Big Data puis PFA | Le Big Data est dû le 13/12, le PFA le 17/12 | Encadrant |
| DEC-021 | Correspondance avec le cahier des charges Big Data | Conditionne la validité de tout le document 07 | Enseignant du module |

**Question ouverte à porter au responsable :** qui arbitre une contradiction entre les deux enseignants des deux modules ? Si les deux cahiers des charges exigent des choses incompatibles, le binôme ne peut pas trancher à leur place, et la soutenance ne peut pas se tenir sur une ambiguïté non levée.
