# 12 — Vision, division du travail et conformité de Mioevents

**Projet :** Mioevents
**Document :** 12_VISION_DIVISION_CONFORMITE
**Version :** 1.1 — format binôme confirmé le 03/12/2026
**Date :** 03/12/2026
**Rédaction :** Ihssane Moutchou, Aymen Ichqarrane
**Encadrant :** Larhlimi Abderrahim — **Établissement :** EMSI
**Statut :** format binôme validé ; trois décisions techniques appliquées et réversibles, confirmation à recueillir (voir §4 et §9)

---

## 1. À quoi sert ce document

Le document 00 dit ce qu'est Mioevents. Ce document répond à trois questions que le document 00 ne traite pas :

1. **qui fait quoi**, précisément, à deux personnes sur les trois lots de rôles du CDC ;
2. **comment on prouve** que les consignes des deux modules et la stack imposée sont respectées ;
3. **quelles décisions bloquantes sont tranchées**, avec quoi, et à quelle condition elles changeraient.

Il ne remplace aucun document antérieur, il ne réécrit aucune exigence, et il ne supprime rien. Il cite les documents existants par section, et il ajoute ce qui manquait : la répartition nominative, la matrice de conformité et la trace des trois décisions.

Les sept anciens documents sont regroupés dans `docs/historique/` avec leur texte conservé ; seuls leurs liens internes vers les anciens documents ont été mis à jour. Ils racontent l'historique du projet et ne sont ni réécrits, ni supprimés.

---

## 2. La vision, en une page

Mioevents mesure et explique **ce que les spectateurs écrivent publiquement** sous des vidéos de football, principalement en **darija** et en **arabizi**, et repère **quand** la conversation s'emballe et **à propos de quoi**.

Quatre questions, quatre réponses attendues :

1. **quel est le climat ?** la répartition du sentiment et son évolution pendant le match ;
2. **de quoi parle-t-on ?** les sujets dominants et le sentiment associé à chacun ;
3. **quand la conversation explose-t-elle, et sur quoi ?** les fenêtres anormales, avec leurs sujets et leurs extraits ;
4. **quelle décision cela appuie-t-il ?** la question propre au module Big Data, traitée dans `07_BIGDATA_PROPOSAL.md`.

**La frontière, en une phrase.** Mioevents ne dit pas ce que pense le public : il dit ce qui a été écrit, dans cette langue, sur cette plateforme, à cette heure. C'est cette phrase qui évite les promesses intenables, et elle est reprise dans chaque document.

**Deux modules, un seul projet.** Le PFA livre un MVP mesuré et démontrable au 17/12/2026 ; le module Big Data livre une chaîne décisionnelle justifiée au 13/12/2026. Les deux partagent les concepts, le modèle de données et les contrats (`00_PROJECT_VISION.md` §3 et §4, `04_ARCHITECTURE.md` §5), et ils s'exécutent selon **deux profils** décrits dans `04_ARCHITECTURE.md`.

**Ce que le projet n'est pas** : un prédicteur de résultat de match, un outil de modération, une collecte exhaustive, un système temps réel à la seconde, ou un profileur d'individus (`00_PROJECT_VISION.md` §7).

**Pourquoi la division compte.** Le tout doit être démontrable par deux personnes en dix journées de travail. Aucun lot ne peut donc dépendre d'une seule personne, et aucun livrable ne peut rester sans relecteur.

---

## 3. La division du travail

### 3.1 Le principe : deux personnes, trois lots, un parcours produit

Le CDC Big Data prévoit un trinôme et **trois lots de rôles**. Le projet est porté par un **binôme** : les trois lots sont conservés et répartis sur deux personnes, **format confirmé par l'enseignant le 03/12/2026** (DEC-052). Aucun lot ne disparaît, et aucun lot n'est repoussé « après la soutenance ».

| Lot du CDC | Rôles du CDC | Contenu dans Mioevents | Porteur proposé | Reprise en cas d'absence |
| :-- | :-- | :-- | :-- | :-- |
| **A** | Ingestion, lakehouse, qualité | Connecteurs, capture de changements, Bronze et Silver, contrôles Great Expectations | Ihssane | Aymen, en mode dégradé |
| **B** | Analytics et ML | Cube Spark SQL, features de fenêtre, modèle Spark MLlib, évaluation | Aymen | Ihssane, en mode dégradé |
| **C** | Orchestration, visualisation, gouvernance | DAG Airflow, MLflow, Superset, Grafana, catalogue, RGPD | Partagé : orchestration Ihssane, restitution et gouvernance Aymen | L'un reprend l'autre |
| **Produit PFA — données** | Aucun rôle du CDC Big Data | Corpus, normalisation, baseline, sujets, fenêtres, agent | Ihssane | Aymen |
| **Produit PFA — service** | Aucun rôle du CDC Big Data | API, page, conteneur, 20 cas, démonstration | Aymen | Ihssane |

Le découpage suit **le sens de la donnée**, pas une préférence. Un côté tient l'amont (données → modèle → agent), l'autre tient l'aval (agrégats → service → restitution), et les deux se rejoignent sur les contrats du document `04_ARCHITECTURE.md` §5. Conséquence utile pour la démonstration : sans l'agent, la page fonctionne ; sans la page, l'API et l'agent fonctionnent. Aucun des deux côtés n'est un point unique de panne pour la soutenance.

### 3.2 La répartition nominative proposée, et réversible

| Personne | Lots portés | Livrables dont elle ou il répond | Point de synchronisation |
| :-- | :-- | :-- | :-- |
| **Ihssane** | A, la moitié « orchestration » de C, le produit données | Sources et licences, import, Bronze et Silver, contrôles, corpus annoté, normalisation, baseline et son score, sujets, fenêtres, agent et ses garde-fous, DAG Airflow, suivi MLflow | Chaque jour, 15 minutes |
| **Aymen** | B, la moitié « restitution et gouvernance » de C, le produit service | Cube et features, modèle distribué, API et page, conteneur, 20 cas, démonstration, Superset et Grafana, catalogue, RGPD, dépôt et planning | Chaque jour, 15 minutes |

**Cette répartition est une proposition du binôme au 03/12/2026.** Elle est réversible : un livrable peut changer de porteur à la synchronisation quotidienne, à condition que le changement soit écrit et que la personne qui reprend ait relu le document concerné. Elle doit être confirmée par Ihssane et annoncée à l'enseignant avec le message du §3.5, et elle répond à la décision DEC-045.

**Ce que cette répartition ne prétend pas.** Elle ne prétend pas que chaque personne ne touche jamais au lot de l'autre : les deux lisent tout, et les deux signent la relecture de chaque livrable remis. Elle ne prétend pas non plus que la charge est exactement égale, parce qu'aucune mesure de charge n'existe au 03/12 : elle sera révisée à J5, quand le premier score et les 20 cas donneront une idée réelle du travail restant.

### 3.3 Ce qui n'est pas divisé

Les éléments suivants appartiennent aux deux personnes, et aucun ne se traite seul :

- les neuf concepts du socle et leur vocabulaire (`00_PROJECT_VISION.md` §4) ;
- les contrats du socle commun (`04_ARCHITECTURE.md` §5) ;
- les 20 cas de test et les 3 contrôles (`02_MVP_L2.md` §7) ;
- les métriques et leurs seuils (`06_EVALUATION.md`) ;
- le journal des décisions (`09_RISKS_GOVERNANCE.md` §7) ;
- le rapport et le support de soutenance ;
- le scénario de démonstration (`10_DEMO_RUNBOOK.md`).

### 3.4 Le rituel de synchronisation

| Quand | Quoi | Sortie |
| :-- | :-- | :-- |
| Chaque jour, 15 minutes | Ce qui est fait, ce qui bloque, ce qui change de porteur | Une ligne datée par personne |
| Chaque vendredi | Revue avec l'encadrant | Décisions mises à jour, statut écrit |
| À chaque changement de contrat | Les deux personnes relisent avant de coder | Contrat daté, aucune modification unilatérale |
| À chaque fin de journée | Une branche fusionnée ou abandonnée | Aucune branche de plus de deux jours |

**Une règle qui protège la démonstration.** `main` reste démontrable à tout moment : aucune fusion ne casse les 20 cas, et une fonctionnalité non finie reste derrière une option désactivée, pas dans le chemin principal.

### 3.5 Le trinôme, assumé et confirmé

Le CDC Big Data exige un trinôme. Le binôme assume l'écart, l'écrit et l'annonce : les trois lots de rôles sont répartis sur deux personnes (§3.1), le périmètre des livrables reste celui du CDC, et l'enseignant a été informé avant la première remise. Ce n'est pas un contournement : c'est une contrainte de formation déclarée, avec sa répartition écrite.

**Réponse de l'enseignant le 03/12/2026 : accord sur le format binôme et sur la répartition des trois lots.** Le message ci-dessous est conservé pour mémoire.

Message envoyé (pour mémoire) :

> **Objet :** Mioevents — binôme pour les deux modules, répartition des trois lots
>
> Bonjour,
>
> Nous suivons le module Processus Décisionnel Big Data en binôme (Ihssane Moutchou et Aymen Ichqarrane), et non en trinôme. Les trois lots de rôles du CDC sont répartis entre nous deux et écrits dans `docs/12_VISION_DIVISION_CONFORMITE.md` §3.1 : lot A (ingestion, lakehouse, qualité) pour Ihssane, lot B (analytics et ML) pour Aymen, lot C (orchestration, restitution, gouvernance) partagé. Le périmètre des livrables reste celui du CDC.
>
> Pouvez-vous nous confirmer cette répartition, et nous indiquer si le format binôme est accepté pour le module ?
>
> Merci,
> Ihssane Moutchou et Aymen Ichqarrane

### 3.6 Git à deux

| Sujet | Règle |
| :-- | :-- |
| Auteur des commits | Les deux personnes écrivent leurs commits ; un historique à un seul auteur est un risque suivi (R-21) |
| Droits d'écriture | Si un compte n'a pas les droits sur le dépôt, il passe par une fourche et une demande de tirage, relue par l'autre avant fusion |
| Branche principale | `main` reste démontrable, et aucune fusion ne casse les 20 cas |
| Message de commit | Une phrase en français qui dit **pourquoi**, pas seulement quoi |
| Ce qui n'est jamais versionné | Secrets, `.env`, données brutes, jetons d'API |

---

## 4. Trois décisions tranchées le 03/12/2026

Les trois décisions qui bloquaient le démarrage sont maintenant tranchées par le binôme. Trois critères ont guidé chaque choix : **le moins de risque immédiat**, **le respect des consignes des deux modules**, et **la réversibilité** — un choix qui peut changer sans jeter le travail déjà fait.

Statut dans le journal : **T** = tranchée par le binôme, confirmation de l'enseignant à recueillir. Une décision tranchée n'est pas une décision validée : elle est appliquée, écrite, et elle peut changer sur un mot de l'enseignant.

### 4.1 DEC-031 — la version de Python : 3.14.4 conservée

| Élément | Réponse |
| :-- | :-- |
| Question | Faut-il un Python 3.11 ou 3.12 dédié, ou garder le 3.14 déjà installé ? |
| Décision | **3.14.4, la version déjà installée.** Aucune installation, aucun changement de version. |
| Pourquoi | PySpark 4.3.0 exige Python 3.11 ou plus et déclare 3.11, 3.12, 3.13 et 3.14 ; la page d'installation officielle indique « Python 3.11 and above » ; l'image Docker officielle de Spark 4.3 tourne elle-même en Python 3.14. Le CDC impose Spark 4.x : 3.14 est donc dans le périmètre supporté. |
| Preuve | `pyspark 4.3.0` sur PyPI (`Requires: Python >=3.11`, classificateurs 3.11 à 3.14) et la page d'installation de PySpark 4.3.0 ; guide de montée de version Spark 4.3 : image Docker en Python 3.14. |
| Risque restant | Une bibliothèque secondaire peut ne pas encore publier de version 3.14. |
| Réponse au risque | Cette bibliothèque s'exécute dans le profil Docker (image officielle), pas dans l'environnement local. Le socle de la baseline tourne déjà sur 3.14 : numpy 2.5.4, pandas 3.1.1 et scikit-learn 1.9.1 mesurés le 03/12. |
| Repli | Si un test de la baseline échoue sur 3.14, un environnement 3.11 dédié est créé le jour même et la décision est réécrite ici. |
| Reste à confirmer | L'encadrant confirme la version ; la confirmation ne bloque pas J1. |

### 4.2 DEC-010 — l'architecture Lambda, retenue

| Élément | Réponse |
| :-- | :-- |
| Question | Lambda, ou Kappa imposé ? |
| Décision | **Lambda retenue**, avec deux chemins et un test de réconciliation dans la couche Gold. |
| Pourquoi | Quatre arguments, développés dans `07_BIGDATA_PROPOSAL.md` §2.3 : le passé n'est pas dans un journal ; le quota interdit de rejouer l'historique depuis la source ; le cas métier a deux dimensions, l'historique et le match en cours ; la réconciliation est démontrable. |
| Garde-fou | Une seule bibliothèque de transformation, appelée par les deux chemins ; un test de réconciliation sur trois fenêtres, dont une avec un pic ; publication bloquée si les deux chemins divergent. |
| Alternative écrite | Kappa reste documenté : il exigerait un journal couvrant tout l'historique, que nos commentaires déjà joués n'ont jamais traversé. |
| Repli | Si l'enseignant refuse Lambda, le choix revient à l'enseignant, et la conséquence est écrite : l'historique sort du dispositif, ce qui contredit la dimension batch du CDC §2. |
| Reste à confirmer | L'enseignant du module confirme le choix ; la confirmation ne bloque pas le travail. |

### 4.3 DEC-054 — Debezium retenu comme source en CDC

| Élément | Réponse |
| :-- | :-- |
| Question | Quelle source événementielle pour satisfaire le CDC §2, qui impose au moins une source en flux ou en CDC ? |
| Décision | **Debezium sur la base de service**, en réplication logique PostgreSQL, avec un **repli « boîte d'envoi »** (table outbox et lecteur planifié). |
| Pourquoi | C'est la source en CDC la plus directe et la plus démontrable : une ligne insérée dans la base de service arrive dans Bronze avec sa date et sa source. Debezium est aussi la variante déjà écrite dans `04_ARCHITECTURE.md` §6 et `07_BIGDATA_PROPOSAL.md` §5. |
| Risque restant | La réplication logique exige une configuration (`wal_level = logical`) sur la base de service, et un connecteur à faire tourner. |
| Réponse au risque | La configuration tient en une ligne dans `docker-compose` ; le repli « boîte d'envoi » produit le même contrat `Connector` sans Debezium, donc le reste de la chaîne ne change pas. |
| Repli | Le lecteur de boîte d'envoi, avec le même contrat et la même horloge d'ingestion ; aucune autre pièce ne bouge. |
| Reste à confirmer | L'enseignant du module confirme la source ; la confirmation ne bloque pas le travail. |

### 4.4 Ce que ces décisions ne changent pas

Aucune ligne de code source n'a été modifiée, `requirements.txt` n'a pas bougé, aucun fichier de conteneur n'a été créé, aucune bibliothèque n'a été installée, et aucune configuration n'a été changée. Les anciens documents restent intacts.

La stack Big Data reste **décrite, pas installée** : elle est prévue au §5.2, et « prévue » ne veut pas dire « installée ». C'est le principe 6 du document 00, et il s'applique aussi à ce document.

---

## 5. Conformité aux consignes et à la stack

### 5.1 Les consignes des deux modules, et où elles sont respectées

| Consigne | Origine | Où c'est respecté | État au 03/12 |
| :-- | :-- | :-- | :-- |
| MVP L2 : 20 cas, démonstration de 10 minutes, score mesuré | CDC PFA | `02_MVP_L2.md` §7, `06_EVALUATION.md`, `10_DEMO_RUNBOOK.md` | Conçu, **aucun cas exécuté** |
| Un événement à la fois, quota d'API respecté | CDC PFA | `02_MVP_L2.md` §2, `03_DATA_STRATEGY.md` §3 | Prévu |
| Sources publiques, budget 0 DH | CDC PFA | `01_REQUIREMENTS.md` §8, `03_DATA_STRATEGY.md` §3 | Respecté par conception |
| Minimisation, identifiant haché, rétention 90 jours | CDC PFA et CDC BD §1 | `03_DATA_STRATEGY.md` §8, `05_DATA_MODEL.md` §6, `07_BIGDATA_PROPOSAL.md` §2.5 | Écrit, purge **non exécutée** |
| Stack imposée : Kafka Connect ou NiFi, Debezium, Delta ou Iceberg, Great Expectations, Spark SQL, Spark MLlib, Airflow, MLflow, Superset, Grafana, catalogue, sécurité | CDC BD §1 | `04_ARCHITECTURE.md` §6, `07_BIGDATA_PROPOSAL.md` §1, tableau §5.2 | **Décrite, non installée** |
| Lambda ou Kappa justifié | CDC BD §2 et §3 | `07_BIGDATA_PROPOSAL.md` §3, `04_ARCHITECTURE.md` §6.3 | **Tranchée : Lambda** |
| Trois couches médaillon Bronze, Silver, Gold | CDC BD §1 et §3 | `05_DATA_MODEL.md` §7, `07_BIGDATA_PROPOSAL.md` §4 | Écrit, **non construit** |
| Au moins une source en flux ou en CDC | CDC BD §2 | `04_ARCHITECTURE.md` §6, `07_BIGDATA_PROPOSAL.md` §5 | **Tranchée : Debezium**, non installé |
| Volume qui justifie un traitement distribué | CDC BD §2 | `07_BIGDATA_PROPOSAL.md` §7 | Méthode écrite, **comptage le 07/12** |
| Trinôme et trois lots de rôles | CDC BD §2 | `12_VISION_DIVISION_CONFORMITE.md` §3, `07_BIGDATA_PROPOSAL.md` §9 | **Binôme validé** le 03/12/2026 (DEC-052) |
| Fiche de proposition d'une page validée avant développement | CDC BD §2 | `07_BIGDATA_PROPOSAL.md` §2 | Rédigée, **non soumise** |
| Sujet distinct des autres groupes | CDC BD §2 | `09_RISKS_GOVERNANCE.md` R-31 | **À déclarer** |
| README, `docker-compose`, jeu de données ou script | CDC BD §4.1 | `07_BIGDATA_PROPOSAL.md` §11 | **À construire** |
| Rapport de 15 à 20 pages, support de 10 à 15 diapositives | CDC BD §4.2 et §4.3 | `07_BIGDATA_PROPOSAL.md` §11 | **À rédiger** |
| Démonstration en direct de la chaîne complète | CDC BD §4.4 | `07_BIGDATA_PROPOSAL.md` §11, `10_DEMO_RUNBOOK.md` | **À préparer**, chemin hors ligne documenté |
| Fiche de contribution individuelle | CDC BD §4.5 | `12_VISION_DIVISION_CONFORMITE.md` §3.2 | **À remplir** en fin de projet |
| Calendrier 04/12 → 17/12, remise Big Data le 13/12 | Encadrant | `08_ROADMAP.md` §0 | Révisé le 03/12 : Big Data prioritaire jusqu'au 13/12 |
| Deux modules, un seul projet, un socle commun | Les deux CDC | `00_PROJECT_VISION.md` §3, `04_ARCHITECTURE.md` §5 | Écrit |
| Aucune métrique inventée ; « non fait » s'écrit « non fait » | Règle interne, `00_PROJECT_VISION.md` §9 | `06_EVALUATION.md` §5, `09_RISKS_GOVERNANCE.md` §5.2 | Respecté dans les documents, **aucune mesure produite** |

### 5.2 La stack imposée, son rôle et son état réel

| Brique imposée | Variante retenue | Rôle dans Mioevents | Où c'est décrit | État au 03/12 |
| :-- | :-- | :-- | :-- | :-- |
| Ingestion en flux | Kafka Connect | Router les sources et le flux du match en cours | `04_ARCHITECTURE.md` §6, `07_BIGDATA_PROPOSAL.md` §4 | Prévu, **non installé** |
| Capture de changements | Debezium sur PostgreSQL | Fournir la source en CDC | `07_BIGDATA_PROPOSAL.md` §5, §4.3 de ce document | **Tranché**, non installé |
| Stockage lakehouse | Delta Lake, Iceberg en repli | Garder Bronze, Silver et Gold avec leur historique | `05_DATA_MODEL.md` §7, `07_BIGDATA_PROPOSAL.md` §4 | Prévu, **non installé** |
| Qualité | Great Expectations | Bloquer un lot non conforme avant Silver | `07_BIGDATA_PROPOSAL.md` §4 | Prévu, **non installé** |
| Cube analytique | Spark SQL | Volume, polarité et sujets par fenêtre | `07_BIGDATA_PROPOSAL.md` §4 et §6 | Prévu, **non installé** |
| Modèle | Spark MLlib | Sentiment à trois classes, avec features de fenêtre | `07_BIGDATA_PROPOSAL.md` §6 | Prévu, **non installé** |
| Orchestration | Airflow | Un DAG, un statut par exécution | `07_BIGDATA_PROPOSAL.md` §4 | Prévu, **non installé** |
| Suivi d'expériences | MLflow | Paramètres, métriques et artefacts par modèle | `07_BIGDATA_PROPOSAL.md` §4 | Prévu, **non installé** |
| Restitution métier | Superset | Trois indicateurs décisionnels depuis Gold | `07_BIGDATA_PROPOSAL.md` §2.4 | Prévu, **non installé** |
| Monitoring | Grafana | Latence, fraîcheur et volume par lot | `07_BIGDATA_PROPOSAL.md` §2.4 | Prévu, **non installé** |
| Catalogue | Table de descriptions versionnée, lignage documenté | Décrire les tables Gold | `07_BIGDATA_PROPOSAL.md` §8 | **À trancher** (DEC-055) |
| Sécurité et RGPD | Minimisation, identifiant haché, 90 jours | Conformité et traçabilité | `03_DATA_STRATEGY.md` §8, `07_BIGDATA_PROPOSAL.md` §2.5 | Écrit, purge **non exécutée** |

**Une phrase à ne pas confondre :** une brique décrite n'est pas une brique installée. Le tableau ci-dessus dit ce qui est **prévu**, et il le dit avec le mot « prévu ». Une seule brique est tranchée à ce jour, et aucune n'est installée.

### 5.3 Ce que « conforme » veut dire ici

Dans ce projet, **conforme** veut dire trois choses ensemble : la consigne est écrite et citée par sa source, un chemin précis la respecte, et une preuve datée peut être produite. Une consigne citée sans chemin n'est pas respectée ; un chemin sans preuve n'est pas démontré.

Ce que « conforme » ne veut pas dire : que la brique tourne. Au 03/12, aucune brique du profil Big Data ne tourne. C'est écrit ici, et le rapport le dira avec la même phrase.

### 5.4 Les écarts connus, écrits et assumés

| Écart | Pourquoi il est assumé | Où il est écrit |
| :-- | :-- | :-- |
| Binôme au lieu du trinôme | Contrainte de formation déclarée et **acceptée par l'enseignant le 03/12/2026**, trois lots répartis sur deux personnes | §3, DEC-052 |
| Volumétrie non encore mesurée | Le comptage est prévu le 07/12 ; aucun chiffre n'est écrit avant | `07_BIGDATA_PROPOSAL.md` §7 |
| Licence du corpus football à confirmer | Le corpus est le nôtre, la licence des corpus secondaires n'est pas confirmée | `03_DATA_STRATEGY.md` §2 |
| Pas de GPU | Un transformeur reste hors périmètre ; la baseline est le résultat | `00_PROJECT_VISION.md` §7, `11_GUIDE_DEBUTANT.md` §10 |
| Une page de commentaires par match | Le quota interdit davantage ; la limite est écrite | `03_DATA_STRATEGY.md` §3 |
| Démonstration hors ligne documentée | Le réseau peut tomber ; le rejeu versionné est le chemin de secours | `10_DEMO_RUNBOOK.md` |

---

## 6. Le démarrage, sans risque (J0 → J3)

| Étape | Quand | Ce qu'on fait | Sortie | Risque évité |
| :-- | :-- | :-- | :-- | :-- |
| **0** | Aujourd'hui, 03/12 | Écrire le périmètre (dedans / dehors), envoyer le message du §3.5, faire **un** appel de quota, compter les commentaires de **trois** vidéos | Quatre notes datées | Croire que le quota suffit, et croire que le format d'équipe est un blocage |
| **1** | 04/12 | Créer le projet installable, épingler les dépendances, écrire **un** premier test qui passe, faire les premiers commits des deux personnes | `pip install -e .` fonctionne, `pytest` passe | Un dépôt où rien ne s'installe, et un historique à un seul auteur |
| **2** | 07/12 | Comptage réel de volumétrie, fiche de proposition d'une page soumise, premier lot CSV importé et dédupliqué | Volumétrie mesurée, fiche soumise, base remplie | Une fiche non conforme découverte trop tard, et un import qui double les lignes |
| **3** | 08/12 | Schéma de base appliqué, normalisation, langue détectée, début de la baseline | Un lot réel, brut et normalisé côte à côte | Une normalisation qui détruit le sens de la négation |

**Ce qui n'est pas fait à J3** : aucun modèle entraîné, aucun endpoint, aucune page, aucune brique de la chaîne Big Data. Le dire à l'avance évite de le découvrir en soutenance.

**Une règle de démarrage.** Une seule chose risquée à la fois. Chaque journée commence par la sortie de la veille vérifiée, et se termine par une note datée. Une journée qui n'a pas produit sa sortie déclenche le plan de repli du document `08_ROADMAP.md` §8, le jour même.

---

## 7. Ce qui reste ouvert, et pourquoi ça ne bloque pas

| Décision | Sujet | Pourquoi elle ne bloque pas | Quand elle est tranchée |
| :-- | :-- | :-- | :-- |
| DEC-055 | Catalogue de métadonnées | Les tables Gold ne sont pas encore construites | Avant la couche Gold, vers J7 |
| DEC-056 | Format du stockage historique | Delta et Iceberg se choisissent à l'installation | À l'installation de la chaîne |
| DEC-057 | Variante d'ingestion en flux | Le contrat `Connector` est écrit, la variante ne le change pas | À l'installation de la chaîne |
| DEC-001 | Nom du dépôt Git | Le dépôt garde son nom, la documentation utilise Mioevents | Après la soutenance, décision de l'encadrant |
| DEC-006 | Deux profils ou architecture unique | Les deux profils sont décrits et appliqués, la validation confirme | Revue de l'encadrant |
| DEC-021 | Fiche d'une page | Elle est rédigée, il reste à la soumettre | J2, après le comptage |
| DEC-045 | Attribution nominative des rôles | La répartition proposée au §3.2 suffit à démarrer | Confirmation par Ihssane, puis annonce |
| DEC-046 | Priorité du MVP jusqu'au 17/12 | Le planning est écrit dans ce sens | Revue de l'encadrant |
| DEC-014 | Volumétrie | Aucun chiffre n'est publié avant le comptage | J2, 07/12 |
| DEC-004 | Corpus d'entraînement | AfriSenti est public et suffit à la baseline | Revue de l'encadrant |
| DEC-027 | Licence des corpus secondaires | Ils restent hors des métriques principales | J2, avec le statut de licence |
| DEC-028 | Rétention de 90 jours | La règle est écrite, la purge s'exécute plus tard | J3, avec la base |

Aucune ligne de ce tableau ne bloque le démarrage : chacune a une date de décision et une réponse provisoire écrite.

---

## 8. Comment vérifier ce document

```bash
# Les trois décisions tranchées, et leur statut
grep -n "DEC-031\|DEC-010\|DEC-054" docs/*.md

# Le journal des décisions reste complet : 60 identifiants uniques
grep -o "DEC-[0-9]\{3\}" docs/09_RISKS_GOVERNANCE.md | sort -u | wc -l

# Le nom du produit est écrit de la même façon partout
grep -rho "Mio[a-zA-Z]*" docs | sort | uniq -c

# Aucun fichier de code n'a bougé
git status --short
```

Résultat attendu : les trois décisions portent le statut **T** et renvoient au §4 ; le journal garde ses 60 identifiants uniques ; le nom du produit n'a qu'une seule orthographe ; `git status` ne montre aucun fichier de code modifié. Aucune mention d'outil interne d'assistance ne figure dans les documents du projet.

---

## 9. Décisions à valider par le responsable

| Décision | Ce qui est appliqué depuis le 03/12 | Ce qui reste à confirmer |
| :-- | :-- | :-- |
| DEC-031 | Python 3.14.4 conservé, supporté par PySpark 4.3.0 | L'encadrant confirme la version |
| DEC-010 | Lambda retenue, avec une bibliothèque de transformation unique et un test de réconciliation | L'enseignant confirme le choix |
| DEC-054 | Debezium sur la base de service, repli « boîte d'envoi » | L'enseignant confirme la source en CDC |
| DEC-052 | Trois lots répartis sur deux personnes | **Confirmé par l'enseignant le 03/12/2026** |
| DEC-045 | Répartition nominative proposée au §3.2 | Ihssane confirme, puis annonce |
| DEC-021 | Fiche de proposition rédigée | Soumission après le comptage du 07/12 |
| DEC-014 | Méthode de volumétrie écrite, sans chiffre | Comptage réel le 07/12 |
| DEC-055, DEC-056, DEC-057 | Variantes non tranchées, sans effet sur le démarrage | À trancher à l'installation de la chaîne |

Tant que ces décisions ne sont pas confirmées, elles sont appliquées et réversibles. Aucune ne justifie d'attendre pour démarrer : le §6 dit exactement par quoi commencer.
