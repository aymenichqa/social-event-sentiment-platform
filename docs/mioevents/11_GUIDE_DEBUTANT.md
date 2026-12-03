# 11 — Comprendre Mioevents, de A à Z

**Projet :** Mioevents
**Document :** 11_GUIDE_DEBUTANT
**Version :** 1.0 — guide de lecture
**Date :** 03/12/2026
**Rédaction :** Ihssane Moutchou, Aymen Ichqarrane
**Encadrant :** Larhlimi Abderrahim — **Établissement :** EMSI
**Statut :** guide de lecture — à lire avant les dix autres documents

---

## 0. Comment lire ce guide, et dans quel ordre lire le reste

Ce document existe pour une raison simple : les onze autres documents sont des documents de travail, écrits pour un encadrant, pas pour quelqu'un qui découvre le sujet. Celui-ci reprend la même matière en langage courant, sans rien inventer et sans rien promettre.

**Si vous avez dix minutes**, lisez les sections 1, 2 et 9.
**Si vous avez une heure**, lisez tout, puis ouvrez le document 00.

**Deux documents à lire avant les autres** : ce guide, puis `12_VISION_DIVISION_CONFORMITE.md` (la division du travail et la conformité aux consignes).

**Ordre de lecture conseillé.**

| Ordre | Document | Pourquoi |
| :-- | :-- | :-- |
| 1 | `11_GUIDE_DEBUTANT.md` (ce document) | Le vocabulaire et le parcours, en clair |
| 2 | `00_PROJECT_VISION.md` §1 à §9 | Ce qu'on construit, pour qui, et ce que « réussi » veut dire |
| 3 | `02_MVP_L2.md` §2, §4, §7 | Le périmètre du L2, le parcours, les 20 cas |
| 4 | `10_DEMO_RUNBOOK.md` §2 | La procédure de démonstration, étape par étape |
| 5 | `01_REQUIREMENTS.md` §3 et §4 | Les exigences, pour vérifier un point précis |
| 6 | `03_DATA_STRATEGY.md` puis `05_DATA_MODEL.md` | Les données : sources, volumétrie, tables |
| 7 | `06_EVALUATION.md` §2, §3, §4 | Ce qu'on mesure et avec quel seuil |
| 8 | `07_BIGDATA_PROPOSAL.md` | Le module Big Data, en entier |
| 9 | `04_ARCHITECTURE.md` | L'architecture des deux profils |
| 10 | `08_ROADMAP.md` | Le planning et les plans de repli |
| 11 | `09_RISKS_GOVERNANCE.md` | Les risques et le journal des décisions |

**Trois règles de lecture, valables partout.**

1. **Un chiffre sans date, dataset, version de modèle et commande n'est pas un résultat.** S'il manque une des quatre informations, le chiffre est une intention, pas une mesure.
2. **Ce qui n'est pas fait s'écrit « non fait ».** Aucun document ne remplit une cellule « à mesurer » avec une valeur inventée.
3. **Tout ce qui coûte plus d'une journée se coupe ou s'annonce.** Le projet a deux modules et dix journées de travail ; un bloc trop gros est un risque, pas une ambition.

---

## 1. Mioevents, en dix lignes

1. Mioevents lit **ce que les spectateurs écrivent publiquement sous des vidéos de football**, principalement en **darija** et en **arabizi** (arabe écrit en lettres latines et en chiffres).
2. Il répond à trois questions : **quel est le sentiment** des commentaires, **de quoi parlent-ils** (arbitrage, VAR, penalty, gardien, ambiance…), et **quand la discussion s'emballe** (les pics).
3. Il produit une **page** : volume, répartition du sentiment, chronologie, et le pic cliquable qui mène aux commentaires concernés.
4. Il expose une **API** : `/health`, `/metrics`, `/events/{id}/metrics`, `/events/{id}/timeseries`, `/events/{id}/comments`.
5. Il contient un **agent** qui répond à une question métier comme « comment réagit le public à cette décision d'arbitrage ? », en appelant de **vrais outils**, en citant **deux sources réelles**, ou en **s'abstenant** avec un motif.
6. Il est mesuré : **macro-F1** du sentiment sur un test tenu à l'écart, **rappel** et **fausses alertes** des pics, **latence** de l'API et de l'inférence.
7. Il tourne sur un **jeu de 20 cas de test** conçus d'avance, exécutés et consignés.
8. Il se démontre en **dix minutes**, avec un **chemin hors ligne** si le réseau tombe.
9. Il est porté par **le même binôme** pour les deux modules : le PFA (application) et le Big Data (chaîne décisionnelle), avec **trois lots de rôles répartis sur deux personnes**.
10. Il ne dit **pas** ce que pense le public : il dit **ce qui a été écrit**, dans **cette langue**, sur **cette plateforme**, à **cette heure**.

**Ce que Mioevents n'est pas.** Ce n'est pas un prédicteur de résultat de match, ce n'est pas un réseau social, ce n'est pas un outil de modération automatique, et ce n'est pas un système qui devine l'opinion de gens qui n'ont pas commenté.

---

## 2. Les trois confusions à éviter, et pourquoi elles coûtent cher

### 2.1 Le PFA et le Big Data ne sont pas deux projets

| Question | PFA | Big Data |
| :-- | :-- | :-- |
| But | Une application qui marche, mesurée, démontrée | Une chaîne de traitement qui transforme et décide |
| Qui l'utilise | Le binôme, en démonstration | Le binôme, en démonstration |
| Ce qui est jugé | 20 cas, un score mesuré, une démo de 10 minutes | Une chaîne complète en trois couches, un rapport et une démo |
| Échéance | **17/12/2026** | **01/01/2027** |
| Ce qui est partagé | Le modèle conceptuel, les données, les métriques | Le modèle conceptuel, les données, les métriques |

Le piège : croire que le Big Data doit être fini le 17/12. Non. Le planning réserve les semaines suivantes : la chaîne avance **en parallèle**, par petites tâches, et ne prend **jamais** les dix journées du MVP. C'est la décision DEC-058 : le MVP est prioritaire jusqu'au 17/12, puis la chaîne prend le relais.

### 2.2 Le corpus darija et le corpus football ne sont pas interchangeables

| Corpus | Rôle | Taille | Ce qu'il prouve |
| :-- | :-- | :-- | :-- |
| **Darija annoté** (AfriSenti `ary`) | Entraînement et test principal | 5 584 / 1 216 / 2 962 | Le modèle sait lire la darija |
| **Football annoté par nous** | Test final, par match | À construire (au moins 800) | Le modèle tient sur **notre** sujet |

Le piège : entraîner et tester sur le même corpus. Si on entraîne sur le football et on teste sur le football, le résultat est flatteur et faux. Le test football est **tenu à l'écart** : aucun match du test n'entre dans l'entraînement (DEC-004, REQ-F-40 et suivantes).

### 2.3 « Estimé » et « mesuré » ne sont pas synonymes

Le CDC demande une **estimation** de volume dans la fiche de proposition, et des **mesures** dans le rapport. Ce n'est pas une contradiction : ce sont deux moments. Le 7 décembre (J2), on compte réellement le nombre de commentaires sur trois vidéos. Avant, la fiche écrit « estimation, méthode, hypothèses, date ». Après, le rapport écrit « valeur mesurée, date, dataset, commande ». Aucun chiffre estimé ne se présente comme mesuré (DEC-014).

---

## 3. Le vocabulaire, en langage simple

| Terme | En clair | Où c'est écrit |
| :-- | :-- | :-- |
| **CDC** | Cahier des charges : le document officiel du module qui liste ce qui est exigé | 00, 01, 07 |
| **Encadrant** | Le professeur qui suit le projet et valide les décisions | 00 §11, 09 §7 |
| **MVP** | Le plus petit produit qui fonctionne de bout en bout | 02 |
| **L2** | Le niveau exigé par le module PFA : produit mesuré, 20 cas, démonstration | 02 §1 |
| **PFA** | Module « Développement et déploiement d'applications intelligentes » | 00 §3 |
| **Big Data** | Module « Processus Décisionnel Big Data » : la chaîne décisionnelle | 00 §3, 07 |
| **Profil d'exécution** | Deux façons de faire tourner le même projet : légère (PFA) et complète (Big Data) | 01 §9, 04 |
| **Dataset** | Un jeu de données, avec sa licence, sa taille et son rôle | 03 §2 |
| **Split** | Découpage entraînement / développement / test | 02 §8, 06 §2 |
| **Macro-F1** | Une note globale de 0 à 1 qui moyenne les classes : ignorer une classe la fait baisser | 06 §3 |
| **Baseline** | Le modèle simple de référence : TF-IDF + régression logistique | 02 §8, 07 §6 |
| **TF-IDF** | Transforme un texte en nombres en valorisant les mots rares mais porteurs de sens | 07 §6 |
| **Régression logistique** | Un classifieur simple, rapide et explicable | 02 §8 |
| **Bootstrap** | Re-tirage de l'échantillon pour obtenir un intervalle : un écart de 2 points n'est pas un gain s'il est dans l'intervalle | 02 §8.2, 06 §4 |
| **Darija** | L'arabe marocain parlé, écrit ici en lettres arabes ou latines | 03 §9 |
| **Arabizi** | Darija écrite en lettres latines et en chiffres (`3`, `7`, `9`) | 03 §9 |
| **Bronze / Silver / Gold** | Trois couches : brut tel que reçu / nettoyé et typé / agrégé pour décider | 05 §7, 07 §4 |
| **Médaillon** | Le nom de cette organisation en trois couches | 05 §7 |
| **Lambda** | Architecture qui garde un chemin par lots (historique) et un chemin en flux (temps réel) | 04 §6.3, 07 §3 |
| **Kappa** | Alternative à Lambda : un seul chemin en flux, sans rejouer l'historique | 07 §3 |
| **Batch / streaming** | Traitement par lots planifiés / traitement au fil de l'eau | 01 §9 |
| **Debezium** | Un lecteur qui surveille la base et copie chaque nouvelle ligne dans le flux | 07 §5 |
| **Kafka** | Un tapis roulant de messages : ils arrivent un par un, dans l'ordre | 07 §4 |
| **Delta Lake / Iceberg** | Un format de table qui garde l'historique des versions, comme un historique de document | 05 §7, 07 §4 |
| **Spark SQL** | Du SQL sur de grandes tables | 07 §4 |
| **MLlib** | La bibliothèque d'apprentissage de Spark : le modèle entraîné à grande échelle | 07 §6 |
| **Airflow** | Le réveil qui lance chaque étape dans l'ordre, avec relance en cas d'échec | 07 §4 |
| **MLflow** | Le cahier de laboratoire qui note chaque modèle, ses paramètres et ses métriques | 07 §4 |
| **Superset** | Les tableaux de bord pour décider | 07 §4 |
| **Grafana** | La surveillance de la chaîne : est-ce que tout tourne ? | 07 §4 |
| **Great Expectations** | Des contrôles automatiques : pas d'identifiant vide, pas de date future | 05 §7, 07 §4 |
| **Catalogue** | La fiche d'identité des tables : propriétaire, description, lignage, fraîcheur | 07 §8 |
| **RGPD** | Les règles de protection des données personnelles | 03 §8, 07 §8 |
| **Abstention** | L'agent refuse de répondre quand il n'a pas assez de données, avec un motif | 02 §5.5 |
| **Empreinte** | Une signature calculée à partir du contenu, pour repérer les doublons sans garder le texte | 05 §4 |
| **Porte de qualité** | Un contrôle bloquant : tant qu'il échoue, on ne passe pas à l'étape suivante | 09 §5.3 |

---

## 4. Le parcours d'un commentaire, de bout en bout

C'est le cœur du projet : un commentaire entre, une information sort. Voici les dix étapes, dans l'ordre, avec ce qui se passe et où c'est écrit.

| # | Ce qui se passe | Où c'est écrit |
| :-: | :-- | :-- |
| 1 | Une **vidéo YouTube** est choisie (URL, identifiant, match, date) | 03 §3 |
| 2 | Le **connecteur** demande les commentaires à l'API, ou lit un **fichier CSV** pour rejouer sans réseau | 03 §3, 10 §3 |
| 3 | Chaque commentaire reçoit un **horodatage d'ingestion**, sa **source**, et une **empreinte** de contenu (déduplication) | 05 §3, 05 §6 |
| 4 | Il est **normalisé** : emojis, URLs, mentions, espaces — sans détruire la négation (`ماشي زوين` reste négatif) | 02 §7 N1–N4 |
| 5 | Sa **langue** et son **script** sont détectés (arabe, latin, mixte) | 02 §7 L1–L3 |
| 6 | Le **sentiment** est prédit (négatif, neutre, positif), avec la **version du modèle** | 02 §7 S1–S2 |
| 7 | Les **sujets** sont attribués (arbitrage, VAR, penalty, gardien, défense, attaque, carton, ambiance, autre) | 02 §7 T1–T2 |
| 8 | Les volumes sont regroupés en **fenêtres de 2 minutes** ; un **score robuste** (médiane + MAD) signale les pics | 02 §7 P1 |
| 9 | La **page** affiche volume, répartition, chronologie, et le pic cliquable vers les commentaires | 02 §6, 10 §2 |
| 10 | L'**agent** répond à une question : il appelle des outils, cite au moins deux extraits réels, ou s'abstient avec un motif | 02 §5 |

**Ce que ce parcours prouve.** Il prouve qu'on ne « devine » pas un sentiment : on l'a calculé sur des textes réels, à une heure réelle, avec une version de modèle connue, et on peut le retrouver dans la base. C'est la différence entre une démonstration et une affirmation.

---

## 5. Le côté PFA, expliqué comme une recette

### 5.1 Les ingrédients

| Ingrédient | Rôle | État réel au 03/12 |
| :-- | :-- | :-- |
| Le corpus darija annoté (AfriSenti `ary`) | Entraîner et tester le sentiment | Licence publique, à télécharger |
| Le corpus football annoté par nous | Tester le modèle sur notre sujet | À annoter (au moins 800 messages) |
| Une base de données | Garder les commentaires, les agrégats, les versions | À créer (le schéma est proposé, pas appliqué) |
| Une API | Servir la page et répondre aux questions | À écrire (aucun endpoint n'existe) |
| Une page | Montrer le résultat | À écrire |
| L'agent | Répondre aux questions métier | À écrire |
| Les 20 cas de test | Vérifier que tout fonctionne | Conçus, aucun n'est exécuté |
| Un conteneur | Lancer la démonstration partout | À écrire (aucun fichier de conteneur) |

**Le constat honnête :** au 3 décembre, le dépôt contient 22 fichiers suivis, dont sept paquets Python réduits à des fichiers d'initialisation : **zéro ligne de logique métier, zéro test**. Ce n'est pas un mauvais signe, c'est le point de départ, et le planning en tient compte.

### 5.2 Les étapes, et ce que chaque étape produit

| Étape | Ce qu'on fait | Ce que ça produit |
| :-- | :-- | :-- |
| 1 | Décrire le périmètre : ce qui est dedans, ce qui est dehors | Un périmètre écrit, pas une discussion |
| 2 | Créer le projet installable et un premier test | `pip install -e .` fonctionne, `pytest` passe |
| 3 | Créer les tables et importer un CSV | Une base remplie, un rapport d'import |
| 4 | Normaliser le texte et détecter la langue | Un lot réel, brut et normalisé côte à côte |
| 5 | Entraîner la baseline sur les splits officiels | Un premier score mesuré, avec sa date et sa version |
| 6 | Attribuer les sujets et détecter les pics | Une chronologie avec un pic réel |
| 7 | Servir l'API et afficher la page | Un parcours complet, du commentaire au tableau |
| 8 | Écrire l'agent et les 20 cas | Un agent qui cite ou s'abstient, 20 cas consignés |
| 9 | Mesurer et analyser les échecs | Un rapport de mesures et trois échecs expliqués |
| 10 | Démonter et remonter la démonstration | Une démonstration qui tient en dix minutes, deux fois |

### 5.3 Ce qu'on montre à la fin, et ce qu'on ne montre pas

**On montre :** un parcours réel, un score mesuré avec son intervalle, un pic détecté avec ses commentaires, un agent qui cite ses sources, et un journal des 20 cas.

**On ne montre pas :** une prédiction de résultat de match, un modèle avancé non mesuré, un tableau de bord rempli de données inventées, ou une démonstration qui dépend du réseau sans chemin de repli.

---

## 6. Le côté Big Data, expliqué simplement

### 6.1 Pourquoi une chaîne, et pas seulement une application

Le module Big Data ne demande pas une application plus grosse : il demande une **chaîne de traitement** qui va de la donnée brute à la décision, avec des étapes nommées, contrôlées, historisées et restituées. C'est pour cela qu'il y a trois couches et non une seule.

### 6.2 Chaque outil, en une phrase

| Outil | À quoi il sert, dit simplement |
| :-- | :-- |
| **Kafka** | Le tapis roulant : les messages arrivent un par un, dans l'ordre, et plusieurs lecteurs peuvent les suivre |
| **Debezium** | Le guetteur de la base : chaque nouvelle ligne est copiée sur le tapis sans modifier l'application |
| **Delta Lake / Iceberg** | La table qui garde son historique : on peut revenir à la version d'hier |
| **Bronze** | La copie brute, telle que reçue, avec la date et la source |
| **Silver** | La copie nettoyée : types, doublons, langues, contrôles |
| **Gold** | Les agrégats prêts à décider : volume, sentiment, sujets, fenêtres |
| **Great Expectations** | Le portier : il refuse un lot avec un identifiant vide ou une date future |
| **Spark SQL** | Le calcul à grande échelle en SQL |
| **MLlib** | L'apprentissage à grande échelle : le modèle du CDC |
| **Airflow** | Le chef d'orchestre : chaque étape tourne dans l'ordre, avec relance |
| **MLflow** | Le cahier de laboratoire : paramètres, métriques et versions de chaque modèle |
| **Superset** | Les tableaux de bord décisionnels |
| **Grafana** | La surveillance : est-ce que la chaîne tourne encore ? |

### 6.3 Ce que la démonstration Big Data montre

Elle montre quatre choses : une ligne insérée dans la base **arrive** dans Bronze avec sa date et sa source ; elle **traverse** Silver avec les contrôles de qualité ; elle **apparaît** dans Gold et sur un tableau de bord ; le **même** résultat est reproductible par une commande documentée.

### 6.4 Ce qu'elle ne remplace pas

La chaîne Big Data **ne remplace pas** le produit PFA. Le produit reste la référence ; la chaîne est la démonstration exigée par le CDC, sur les mêmes données et les mêmes métriques. C'est écrit dans le document 07 §6, et c'est la nuance qu'un jury attend : on ne prétend pas que MLlib améliore le produit, on démontre que la chaîne distribue l'apprentissage.

---

## 7. Les vingt cas de test, en français simple

Ces vingt cas vérifient que le produit fait ce qu'il promet. Ils sont **conçus** au 3 décembre et **non exécutés** : la colonne « résultat » se remplit à l'exécution, jamais avant.

| Groupe | Cas | Ce que ça vérifie, en clair |
| :-- | :-- | :-- |
| **Collecte** | C1–C4 | Un fichier ou une page réelle remplit la base, sans doublon, avec le quota noté |
| **Collecte** | C5–C6 | Une erreur de quota est signalée clairement, et une relance ne crée pas de doublon |
| **Normalisation** | N1–N4 | La négation, les emojis et les URL sont traités sans détruire le sens |
| **Langue** | L1–L3 | L'arabe, l'arabizi et le mélange arabe-français sont bien reconnus |
| **Sentiment** | S1–S2 | 100 textes reçoivent un score entre 0 et 1, et un repli sur la baseline est marqué comme dégradé |
| **Sujets** | T1–T2 | Un commentaire sur l'arbitrage reçoit le bon thème, et un hors-sujet reçoit « autre » |
| **Pics** | P1 | Un pic injecté est détecté à une fenêtre près, avec son sujet |
| **Agent** | A1–A2 | Une question métier reçoit deux outils et deux citations ; une question hors périmètre reçoit une abstention motivée |

**Trois contrôles en plus**, qui ne sont pas dans les vingt cas parce qu'ils vérifient un service, pas une fonction : `GET /health` répond avec la version ; une métrique sur un événement vide répond 0 sans erreur 500 ; un clone reproduit le parcours en 15 minutes.

---

## 8. Les chiffres et les dates à retenir

| Élément | Valeur | Sens |
| :-- | :-- | :-- |
| Macro-F1 baseline, test darija | ≥ 0,50 (cible 0,55) | Le minimum du modèle simple |
| Macro-F1 modèle retenu, test darija | ≥ 0,60 (cible 0,65) | Le minimum du modèle retenu |
| Macro-F1 test football | ≥ 0,55 (cible 0,65) | Le test sur **notre** sujet |
| Accord inter-annotateurs | ≥ 0,60 | En dessous, le corpus n'est pas utilisable |
| Note de l'agent | 70/80 | Zéro sur la sobriété pour Q7 et Q9 |
| Nombre de cas de test | 20 + 3 contrôles | Conçus d'avance, exécutés et consignés |
| Volume minimal pour que l'agent réponde | 20 commentaires | En dessous, il s'abstient |
| Durée de la démonstration | 10 minutes (+ 5 de marge) | Deux passages, dont un hors ligne |
| Rétention des commentaires bruts | 90 jours | Les agrégats restent |
| Corpus darija | 5 584 / 1 216 / 2 962 | Entraînement / développement / test |
| Volume du corpus football | ≥ 800 messages | Test final, tenu à l'écart |
| Date de comptage de volumétrie | 7 décembre 2026 | Estimer devient mesurer |
| Rendu du MVP L2 | **17 décembre 2026** | La démonstration et le rapport |
| Soutenance / rendu Big Data | **1er janvier 2027** | La chaîne et le rapport |

**Un chiffre sans les quatre informations** (date, dataset, version, commande) **n'est pas publiable**. C'est la règle la plus utile du document 06.

---

## 9. Le plan « moins de risque », étape par étape

Chaque étape évite un risque précis. L'ordre est choisi pour qu'aucune étape ne dépende d'une étape non commencée.

| Étape | Quand | Ce qu'on fait | Le risque évité |
| :--: | :-- | :-- | :-- |
| **0** | Aujourd'hui 03/12 | Écrire le périmètre (dedans / dehors), vérifier le quota par **un** appel, compter les commentaires de **trois** vidéos, et envoyer le message à l'enseignant (binôme + trois lots) | Croire que le quota suffit, et croire que l'équipe est un blocage |
| **1** | 04/12 | Créer le projet installable, les dépendances épinglées, et **un** premier test qui passe | Un dépôt où rien ne s'installe |
| **2** | 04–05/12 | Schéma de base, import d'un CSV, déduplication | Un import qui double les lignes |
| **3** | 07/12 | Comptage réel de volumétrie, fiche de proposition d'une page | Une fiche non conforme, découverte trop tard |
| **4** | 07–08/12 | Normalisation, langue, baseline TF-IDF + régression logistique sur les splits officiels | Un premier score qui n'existe pas |
| **5** | 09–11/12 | Collecte réelle d'une page, API, page, agent | Un parcours qui ne se démontre pas |
| **6** | 14–17/12 | 20 cas, intégration continue, conteneur, mesures, trois échecs, démonstration deux fois, rapport L2 | Une soutenance qui dépend de l'improvisation |
| **7** | Après 17/12 | Fiche Big Data, conteneurs Kafka/Debezium, couches Bronze à Gold | Le Big Data qui prend le temps du MVP |

**La règle qui protège les deux modules :** jusqu'au 17/12, une heure prise au Big Data se prend sur son rapport, **jamais** sur le MVP. Après le 17/12, le MVP est terminé et la chaîne prend le temps disponible.

---

## 10. Ce qu'on ne promet pas

Dire « non » à temps vaut mieux que promettre et échouer. Les éléments suivants sont hors périmètre, et le rapport le dit.

- **Un modèle à base de transformeur** (DarijaBERT, MARBERT) : sans GPU, c'est deux à trois jours pour un gain incertain. Le rapport présente la baseline comme résultat et le transformeur comme travail futur.
- **Un agent à base de grand modèle de langage** : coût, non-déterminisme, et aucun besoin pour « deux outils réels, deux citations, une abstention ».
- **Une architecture Kappa** : Lambda est la décision, avec son risque de duplication et son test de réconciliation (DEC-010).
- **Un outil de catalogue dédié** (DataHub, OpenMetadata) : une table de descriptions versionnée et un lignage documenté peuvent suffire, et le rapport le dit.
- **La collecte exhaustive d'un match** : impossible avec le quota ; on collecte une page par match et on le documente.
- **X/Twitter en production** : payant, hors budget.
- **Une page riche en animations** : trois visualisations et un filtre suffisent à démontrer le parcours.
- **Une longueur exacte du corpus** : on l'estime d'abord, on la mesure ensuite, jamais l'inverse.

---

## 11. Les phrases exactes pour la soutenance

**À dire telle quelle :**

1. « Nous mesurons le sentiment de **commentaires publics**, pas l'opinion du public. »
2. « Le volume ne justifie pas le traitement distribué : la chaîne existe parce que le CDC l'exige, et nous **démontrons** qu'elle fonctionne. »
3. « Le corpus football est notre **test final**, pas notre entraînement. »
4. « Ce chiffre est mesuré le **[date]**, sur **[dataset]**, version **[v]**, commande **[c]**. »
5. « Ce cas n'a pas été exécuté : il est marqué **non exécuté**, et il le restera dans le rapport. »
6. « Notre binôme porte les trois lots du CDC : le lot C est partagé, et la répartition est écrite. »
7. « Le test darija contient **[n]** exemples, et le test football **[m]** : ce ne sont pas les mêmes. »
8. « Si le réseau tombe, nous rejouons le corpus versionné : la démonstration **ne dépend pas** du réseau. »

**À ne jamais dire :**

- « Le modèle **prédit** ce que pense le public. »
- « Le résultat est **fiable à 90 %**. »
- « Le Big Data est **fini** » tant que la chaîne n'est pas démontrée.
- « On a **utilisé** tel outil » alors qu'il n'est pas installé.

---

## 12. Ce qui a été nettoyé le 03/12 (audit)

**Cinq incohérences corrigées :**

1. Le document 07 donnait un seuil darija de 0,60 pour la baseline : corrigé en 0,50 pour la baseline et 0,60 pour le modèle retenu, conformément aux documents 02 et 06.
2. Le document 09 annonçait un signal d'alerte « inférieur à 0,50 » sans préciser l'objet : corrigé en « sous le seuil de l'objet évalué ».
3. Le document 01 sautait de `REQ-F-33` à `REQ-F-40` sans explication : la lacune `REQ-F-34 à F-39` est maintenant documentée comme série réservée, non attribuée.
4. Le document 01 marquait la décision d'équipe comme « Décidée » alors que le journal la donnait « ouverte » : le statut est unifié en « proposée » (P), avec l'annonce à faire à l'enseignant.
5. Le document 08 exigeait que huit décisions soient tranchées dès J1 : le critère est devenu « statut écrit : tranchée, reportée ou en attente motivée ».
6. **Trois décisions bloquantes ont été tranchées le 03/12/2026** par le binôme, avec justification et repli : la version de Python (DEC-031, 3.14.4 conservé), Lambda (DEC-010, retenu avec le test de réconciliation), et la capture de changements (DEC-054, Debezium avec repli « boîte d'envoi »). Elles sont détaillées dans `12_VISION_DIVISION_CONFORMITE.md` §4 ; seule la confirmation de l'enseignant reste à recueillir.

Les autres décisions se prennent en écrivant le code, pas en attendant une réponse. **Aucune métrique n'a été inventée, aucun fichier de code n'a été touché, et les anciens documents n'ont pas été modifiés : `git status` ne montrait que `docs/mioevents/` avant l'envoi du 03/12.**

---

## 13. Où poser une question, et à qui

| Sujet | Qui répond | Où c'est écrit |
| :-- | :-- | :-- |
| Le périmètre du module, les livrables, la soutenance | Enseignant du module | 00 §11, 09 §8 |
| L'architecture, le planning, les priorités | Encadrant | 08 §9, 09 §5.5 |
| Les données, l'annotation, les seuils | Binôme, puis encadrant | 03 §7, 06 §11 |
| La chaîne Big Data, les outils imposés | Enseignant du module Big Data | 07 §14 |
| Les accès, les clés, les quotas | Binôme | 03 §3, 10 §1 |

**Une question sans réponse écrite n'est pas une décision.** Elle reste dans le journal des décisions avec son statut « ouverte », et le rapport la cite. C'est plus honnête que de la trancher seul et de la découvrir en soutenance.
