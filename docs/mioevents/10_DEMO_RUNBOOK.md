# 10 — Runbook de démonstration de Mioevents

**Projet :** Mioevents
**Document :** 10_DEMO_RUNBOOK
**Version :** 1.0 — procédure cible
**Date :** 03/12/2026
**Rédaction :** Ihssane Moutchou, Aymen Ichqarrane
**Encadrant :** Larhlimi Abderrahim — **Établissement :** EMSI
**Statut :** procédure cible — voir l'avertissement ci-dessous

---

## 0. Avertissement

À la date du 03/12/2026, **aucune des étapes de ce runbook n'est exécutable** : le dépôt contient 22 fichiers suivis, dont sept paquets Python réduits à des fichiers d'initialisation, aucune ligne de logique métier, aucun test, aucun fichier d'installation de projet, aucun conteneur.

Ce document décrit donc la **procédure cible**, avec pour chaque étape son état réel : `disponible`, `à écrire`, `à vérifier`. Il ne prétend pas qu'une commande fonctionne aujourd'hui.

L'objectif de ce runbook est précis : qu'une personne extérieure au binôme, depuis un clone, obtienne un tableau de bord alimenté en **quinze minutes**, sans aide orale.

---

## 1. Prérequis

| Prérequis | Version ou état | Statut au 03/12/2026 |
| :-- | :-- | :-- |
| Système | Windows avec environnement de type Unix, ou Linux | Disponible |
| Python | **3.14.4** — supporté par PySpark 4.3.0 (3.11 à 3.14) | Tranchée le 03/12 (DEC-031) |
| Gestionnaire de paquets Python | Fourni avec Python | Disponible |
| Conteneurs | Version 29.9.3 | Disponible |
| Java | Version 21 LTS | Disponible |
| Accès à l'API de collecte | Clé et quota | **À vérifier** |
| Corpus de démonstration | Jeu versionné de 500 messages | **À produire** |
| Connexion réseau | Nécessaire pour la collecte, non pour le rejeu | Disponible |

**Un prérequis non vérifié n'est pas un prérequis.** La clé d'API et le corpus de démonstration doivent être vérifiés au plus tard le 9 décembre, sinon la démonstration repose sur une hypothèse.

---

## 2. Procédure cible, étape par étape

Chaque étape indique la commande **attendue** et son état. Les commandes sont décrites en clair, sans être exécutées ici.

| # | Étape | Commande ou action attendue | Résultat observable | État |
| :-: | :-- | :-- | :-- | :-- |
| 1 | Récupérer le dépôt | `git clone <url>` puis entrer dans le dossier | Dossier présent, 22 fichiers suivis | Disponible |
| 2 | Créer l'environnement | `python -m venv .venv` puis activation | Environnement actif | À écrire dans la procédure |
| 3 | Installer le projet | `pip install -e .` puis les dépendances épinglées | Installation terminée sans erreur | **À écrire** : aucun fichier d'installation de projet |
| 4 | Configurer les secrets | Copier le fichier d'exemple, renseigner la clé de collecte | Fichier d'environnement présent, aucune clé versionnée | **À écrire** : aucun fichier d'exemple |
| 5 | Démarrer la base | Ordonnancement de conteneurs, service de base | Base accessible | **À écrire** : aucun fichier d'orchestration |
| 6 | Appliquer le schéma | Commande de migration | Tables créées | **À écrire** : aucune migration |
| 7 | Charger le corpus de démonstration | Commande de chargement du jeu versionné | 500 messages en base | **À écrire** |
| 8 | Démarrer le service | Commande de démarrage de l'API | `/health` répond avec la version | **À écrire** |
| 9 | Démarrer l'interface | Commande de démarrage de l'interface | Page accessible en local | **À écrire** |
| 10 | Vérifier le parcours | Ouvrir la page, créer un événement, consulter les agrégats | Volume, sentiment et sujets affichés | **À écrire** |
| 11 | Collecter réellement | Déclencher une collecte d'une page | Lot terminé, volume collecté affiché | **À écrire** |
| 12 | Interroger l'agent | Poser une question métier | Réponse avec deux citations, ou abstention | **À écrire** |
| 13 | Lire le score mesuré | Ouvrir le fichier de métriques daté | Valeur, dataset, version, commande | **À écrire** |

**Lecture de la colonne « état ».** Douze étapes sur treize sont à écrire. C'est un constat, pas une critique : le runbook existe pour rendre ce travail visible et vérifiable, pas pour décorer le rapport.

---

## 3. Le chemin hors ligne

Le chemin hors ligne est **obligatoire**, pas optionnel.

| Étape | Action | Pourquoi |
| :-- | :-- | :-- |
| 1 | Charger le corpus de démonstration versionné | Fonctionne sans réseau |
| 2 | Lancer l'analyse sur ce corpus | Aucune dépendance à l'API |
| 3 | Afficher le tableau de bord | Résultat identique au parcours réel |
| 4 | Annoncer explicitement « jeu de démonstration » à l'écran | Aucune ambiguïté sur l'origine |

**Pourquoi ce chemin existe.** Parce que le jour de la soutenance, le réseau peut tomber, le quota peut être épuisé ou une vidéo peut être retirée. Un parcours qui ne fonctionne que sur Internet n'est pas un parcours de démonstration, c'est un pari.

---

## 4. Scénario de démonstration, minute par minute

| Minute | Action à l'écran | Ce que l'on dit | Ce que l'on ne dit pas |
| :-- | :-- | :-- | :-- |
| 0–1 | Le dépôt, le document de référence, la structure | « Mioevents mesure les réactions du public à un match, pas le résultat du match. » | « C'est un outil de veille complet. » |
| 1–2 | Création de l'événement, des équipes et des entités | « Un événement, ses équipes, ses joueurs, ses mots-dièses. » | « On couvre toutes les plateformes. » |
| 2–3 | Déclenchement d'une collecte réelle | « Une collecte réelle, avec son lot, son volume et son empreinte. » | « On collecte tout. » |
| 3–4 | Texte brut et texte normalisé côte à côte | « Le brut est conservé : la darija et l'arabizi sont traités comme des textes, pas comme du bruit. » | « Le modèle comprend la darija. » |
| 4–5 | Sentiment, score, sujets, mots-clés | « Trois classes, un score, des thèmes de football. » | « Le sentiment est fiable à 100 %. » |
| 5–6 | Chronologie, pic, alerte, extraits | « Voilà le moment où la conversation a explosé, et sur quoi. » | « Un pic signifie un mécontentement. » |
| 6–7 | Question à l'agent | « L'agent cite ses sources ou s'abstient. » | « L'agent a toujours raison. » |
| 7–8 | Score mesuré, dataset, version | « Voici le premier score mesuré, avec son dataset et sa version. » | « Le modèle est meilleur que l'état de l'art. » |
| 8–9 | Trois échecs analysés | « Voici ce qui ne marche pas encore, et pourquoi. » | « Ce sont des cas isolés. » |
| 9–10 | Limites et décisions en attente | « Voici les limites et les décisions qui restent à valider. » | « Tout est terminé. » |

**La règle du scénario.** Chaque phrase de la colonne « ce que l'on dit » doit correspondre à ce qui est visible à l'écran, à cette minute. Une phrase qui n'est pas appuyée par un écran est une promesse, pas une démonstration.

---

## 5. Dépannage

| Symptôme | Cause probable | Action |
| :-- | :-- | :-- |
| L'installation échoue sur une dépendance du modèle | Version de Python inadaptée | Utiliser la version tranchée, ou installer la baseline seule |
| La base ne démarre pas | Service de conteneurs arrêté ou port occupé | Démarrer le service, changer le port, vérifier les journaux |
| Le schéma n'est pas appliqué | Migration non exécutée | Exécuter la migration, vérifier les tables |
| La collecte renvoie une erreur de quota | Quota épuisé | Basculer sur le corpus de démonstration et l'annoncer |
| La collecte renvoie une erreur de permission | Vidéo non publique ou retirée | Choisir une autre vidéo, ou basculer hors ligne |
| La page est vide | Service arrêté ou filtres trop restrictifs | Vérifier `/health`, élargir la fenêtre |
| L'agent répond sans citation | Garde-fou non actif | Vérifier le garde-fou, ne pas présenter la réponse |
| Le score affiché n'a pas de fichier | Valeur non mesurée | Retirer la valeur de l'écran et du discours |
| La démonstration dépasse quinze minutes | Étapes non préparées | Rejouer la procédure, supprimer une étape non essentielle |
| Le réseau tombe | Panne ou quota | Basculer hors ligne et l'annoncer clairement |

---

## 6. Liste de vérification avant la soutenance

À faire la veille, puis une heure avant.

- [ ] Le clone neuf s'installe sans intervention manuelle.
- [ ] Le corpus de démonstration se charge en une commande.
- [ ] Une collecte réelle a été testée dans les 24 heures.
- [ ] La page s'ouvre et affiche volume, sentiment et un pic.
- [ ] L'agent répond avec deux citations sur une question type.
- [ ] L'agent s'abstient sur une question hors périmètre.
- [ ] Le fichier de métriques daté est présent et lisible.
- [ ] Le tableau des trois échecs est rempli.
- [ ] Le chemin hors ligne a été testé réseau coupé.
- [ ] La démonstration complète a été rejouée deux fois.
- [ ] Aucune clé d'API n'apparaît à l'écran.
- [ ] Aucune diapositive ne présente un chiffre non mesuré.
- [ ] Le chronomètre est prévu, et le point d'arrêt à dix minutes est connu.
- [ ] Une copie locale des documents et des captures est disponible hors ligne.

---

## 7. Ce qu'il ne faut pas affirmer pendant la démonstration

- « Nous collectons tous les commentaires. » Faux : les quotas et les conditions l'interdisent.
- « Le modèle comprend la darija. » Faux : il classe un échantillon, avec des erreurs mesurées.
- « Un pic signifie que le public est mécontent. » Faux : un pic signifie que le volume augmente.
- « L'agent a toujours raison. » Faux : il cite ses sources ou s'abstient.
- « C'est prêt pour la production. » Faux : c'est un MVP académique, mono-utilisateur.
- « Nous remplaçons les plateformes de veille commerciales. » Faux : le périmètre est un match, une source, une question.
- « Le score est meilleur que l'état de l'art. » Faux : la comparaison porte sur une baseline et un corpus donné.
- « Tout est terminé. » Faux : les décisions en attente sont listées et datées.

---

## 8. Preuves à montrer après la démonstration

| Preuve | Où elle se trouve | Ce qu'elle établit |
| :-- | :-- | :-- |
| Fichier de métriques daté | Dossier des rapports | Le score a été mesuré, avec dataset et version |
| Journal d'exécution des 20 cas | Dossier des tests | Les cas ont été exécutés, y compris ceux qui échouent |
| Tableau des trois échecs | Rapport, section d'analyse | Les échecs ont été analysés |
| Rapport de volumétrie | Dossier des rapports | La volumétrie a été mesurée, avec méthode |
| Journal des décisions | Ce dossier, document 09 | Les décisions et leur statut sont traçables |
| Journal de lot | Dossier des rapports | Une collecte réelle a eu lieu, avec volume et empreinte |

---

## 9. La seconde démonstration : la chaîne Big Data

Le CDC du module Big Data exige une démonstration en direct **de l'ingestion au tableau de bord**, sans simulation. Elle est distincte de la démonstration du MVP, et elle ne la remplace pas.

| Étape | Ce qui est montré | Ce qui prouve que ce n'est pas simulé |
| :-: | :-- | :-- |
| 1 | Une ligne insérée dans la base de service | Elle apparaît en Bronze avec son horodatage et sa source |
| 2 | Un lot rejeté par Great Expectations | Le rapport de contrôle nomme la règle et la ligne fautive |
| 3 | Une table Silver et une table Gold | Le cube répond en SQL sur les données du lot |
| 4 | Une exécution du DAG Airflow | Statut par tâche, avec identifiant d'exécution |
| 5 | Une expérience MLflow | Paramètres, métriques et artefact de la même exécution |
| 6 | Un tableau de bord Superset | Trois indicateurs issus de Gold |
| 7 | Le monitoring Grafana | Latence et fraîcheur du lot qui vient de passer |

**Une règle stricte.** Si une étape est simulée, elle est annoncée comme simulée. Une chaîne qui « a l'air » de tourner et qui rejoue un fichier préparé n'est pas une démonstration : c'est une capture.

---

## 10. Limites connues de la démonstration

| Limite | Ce qu'il faut dire |
| :-- | :-- |
| La collecte porte sur une seule vidéo | « Une page de commentaires, pas l'ensemble du match. » |
| Le corpus de démonstration est petit | « 500 messages versionnés, pour la démonstration hors ligne. » |
| Le test par match est limité | « Le test football porte sur peu de matchs : la généralisation est suggérée, pas démontrée. » |
| L'agent est évalué sur dix questions | « Une recette, pas une évaluation statistique. » |
| L'interface est mono-utilisateur | « Pas de comptes multiples, pas de rôles. » |
| L'infrastructure est locale | « Une machine, pas un déploiement en production. » |

---

## 11. Décisions en attente d'approbation

| ID | Question | Qui valide |
| :-- | :-- | :-- |
| DEC-024 | Autoriser le basculement sur le corpus importé en cas d'échec de collecte | Encadrant |
| DEC-047 | Confirmer que les fins de semaine servent à la préparation de la démonstration | Binôme |
| DEC-049 | Valider le corpus de démonstration de 500 messages comme jeu officiel | Encadrant |
| DEC-050 | Valider la durée de démonstration de dix minutes, avec marge de cinq | Encadrant |
| DEC-051 | Confirmer que la démonstration hors ligne est présentée comme telle, sans la masquer | Encadrant |
| DEC-059 | Valider que les deux démonstrations sont distinctes : MVP pour le PFA, chaîne complète pour le Big Data | Encadrant et enseignant du module |
| DEC-060 | Confirmer que l'étape simulée de la chaîne Big Data sera annoncée comme simulée, sans exception | Enseignant du module |

**La question à poser avant la soutenance :** la démonstration doit-elle montrer la collecte réelle en direct, avec le risque de panne, ou le corpus importé, avec le risque d'un auditoire qui doute du caractère réel du parcours ? Notre position est de montrer la collecte réelle si elle a été testée dans les 24 heures, et de basculer en l'annonçant sinon. C'est un arbitrage qui appartient à l'encadrant.
