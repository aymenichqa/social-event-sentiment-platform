# 01 — Exigences de Mioevents

**Projet :** Mioevents
**Document :** 01_REQUIREMENTS
**Version :** 1.0 — proposition de référence
**Date :** 03/12/2026
**Rédaction :** Ihssane Moutchou, Aymen Ichqarrane
**Encadrant :** Larhlimi Abderrahim — **Établissement :** EMSI
**Statut :** proposition à valider (voir §12)

---

## 1. Comment lire ce document

Chaque exigence porte un identifiant stable, une priorité, un critère de vérification et sa source.

- **Priorité** : `D` = doit, `S` = devrait, `P` = pourrait, `N` = ne sera pas fait dans ce cycle.
- **Critère de vérification** : ce que l'on observe pour dire « c'est fait ». Un critère qui ne peut pas être observé n'est pas un critère, c'est une intention.
- **Source** : d'où vient l'exigence. Trois sources possibles :
  - `CDC PFA` → `docs/historique/01_cahier_des_charges.md` (exigences F1–F8, NF1–NF15) ;
  - `CDC BD` → cahier des charges « Processus Décisionnel Big Data ». **Ce document n'est pas présent dans le dépôt.** Les exigences marquées `CDC BD` sont donc des reformulations à confronter au document réel avant d'être considérées comme contractuelles ;
  - `Mioevents` → exigence nouvelle introduite par cette réorganisation documentaire (agent, garde-fous, socle commun).

**Deux avertissements de méthode.**

1. Aucun seuil de performance n'est inventé ici. Les seuils repris viennent du CDC PFA (§10.2) ; ils sont rappelés comme des **cibles**, pas comme des résultats.
2. Les exigences `CDC BD` sont volontairement formulées de façon vérifiable (mesurer, rejouer, comparer), et non de façon technologique (« utiliser Kafka »). Une exigence technologique n'est pas évaluable ; l'architecture qui la porte l'est.

---

## 2. Périmètre commun et périmètres séparés

| Niveau | Contenu |
| :-- | :-- |
| **Commun** | Concepts du §4 de `00_PROJECT_VISION.md`, modèle de données, vocabulaire, politique de données et de secrets |
| **PFA (MVP)** | Un événement à la fois, une source principale, sentiment, sujets, pics, tableau de bord, agent, mesures |
| **Big Data** | Historique multi-matchs, volumétrie, ingestion rejouable, qualité, orchestration, traitement distribué, restitution décisionnelle |
| **Hors projet** | Voir §8 |

Une exigence commune ne peut pas être satisfaite par un seul module : elle est satisfaite quand les deux profils d'exécution produisent le même résultat sur les mêmes données. C'est le cas, par exemple, de `REQ-BD-09` (modèle de données partagé).

---

## 3. Exigences fonctionnelles — socle et MVP

| ID | Exigence | Prio | Critère de vérification | Source |
| :-- | :-- | :-: | :-- | :-- |
| REQ-F-01 | Créer un événement (nom, date, compétition, équipes) | D | `POST /events` renvoie 201 et l'événement est relu par `GET /events/{id}` | CDC PFA F1.1 |
| REQ-F-02 | Associer des entités suivies (joueur, équipe, hashtag, alias) | D | Trois entités créées apparaissent dans `GET /events/{id}/entities` | CDC PFA F1.2 |
| REQ-F-03 | Définir la fenêtre d'analyse (début, fin, fuseau) | D | Un événement sans fenêtre est refusé avec un message explicite (422) | CDC PFA F1.3 |
| REQ-F-04 | Configurer au moins une source par événement | D | Une source désactivée rend la collecte refusée avec un message explicite | CDC PFA F1.3, F2.2 |
| REQ-F-05 | Importer un fichier CSV de commentaires | D | 500 lignes valides importées, 0 doublon, rapport d'import produit | CDC PFA F2.1 |
| REQ-F-06 | Collecter les commentaires d'une vidéo YouTube publique | D | Une page de 100 commentaires récupérée, `source_id` renseigné, quota consommé mesuré | CDC PFA F2.2 |
| REQ-F-07 | Dédupliquer par identifiant source et empreinte de texte | D | Un réimport du même fichier ne crée aucune nouvelle ligne | CDC PFA F2.3 |
| REQ-F-08 | Journaliser une erreur d'API et permettre de la rejouer | D | Panne simulée : le lot est en échec avec un message ; la relance réussit | CDC PFA F2.4 |
| REQ-F-09 | Planifier une collecte répétée pendant un match | S | Quatre exécutions au moins sont tracées sur dix minutes | CDC PFA F2.5 |
| REQ-F-10 | Conserver le texte brut et produire un texte normalisé | D | 100 % des lignes portent les deux colonnes, et le brut est immuable | CDC PFA F3.1 |
| REQ-F-11 | Normaliser sans détruire la négation, les emojis informatifs et l'intensité | D | Jeu de 20 cas limites : 20/20 conformes aux attentes documentées | CDC PFA F3.2 |
| REQ-F-12 | Identifier la langue et le script (arabe, latin, mixte) | D | Précision au moins 90 % sur 200 messages annotés manuellement | CDC PFA F3.3 |
| REQ-F-13 | Prédire un sentiment à trois classes avec un score de confiance | D | 100 textes produisent 100 prédictions, chaque score dans `[0,1]` | CDC PFA F4.1 |
| REQ-F-14 | Comparer les réactions par équipe, joueur et sujet | D | Agrégat par entité disponible dans l'API et dans le tableau de bord | CDC PFA F4.2 |
| REQ-F-15 | Exposer une baseline et un modèle avancé évalués sur le même test | D | Deux rapports de métriques comparables, mêmes splits, dans `reports/` | CDC PFA F4.3 |
| REQ-F-16 | Afficher des exemples représentatifs par classe | S | Cinq exemples par classe, avec leur score | CDC PFA F4.4 |
| REQ-F-17 | Extraire le top des mots-clés d'un événement | D | Top 20 avec fréquence et score, recalculable par commande | CDC PFA F5.1 |
| REQ-F-18 | Classer les commentaires par thème football | D | Au moins 80 % des commentaires classés dans un thème ou dans « autre » | CDC PFA F5.2 |
| REQ-F-19 | Exposer le sentiment moyen par thème | D | Table thème × sentiment visible dans l'API | CDC PFA F5.3 |
| REQ-F-20 | Agréger le volume par fenêtre de deux minutes | D | Série temporelle complète sur la durée de l'événement | CDC PFA F6.1 |
| REQ-F-21 | Détecter les fenêtres anormales | D | Rappel au moins 70 % et au plus deux fausses alertes par heure | CDC PFA F6.2 |
| REQ-F-22 | Attacher trois sujets et trois extraits à un pic | D | Chaque alerte affiche trois sujets et trois extraits | CDC PFA F6.3 |
| REQ-F-23 | Corréler un pic à un fait de match si la chronologie est fournie | S | Import d'une chronologie : correspondance à ±2 minutes affichée | CDC PFA F6.4 |
| REQ-F-24 | Consulter les alertes, sans envoi automatique | D | Liste des alertes avec statut lu / non lu ; aucun message sortant | CDC PFA F6.5 |
| REQ-F-25 | Afficher volume, répartition du sentiment et évolution | D | Trois visualisations alimentées par l'API | CDC PFA F7.1 |
| REQ-F-26 | Filtrer par événement, période, source, langue et thème | D | Chaque filtre modifie les agrégats de façon observable | CDC PFA F7.2 |
| REQ-F-27 | Classer les joueurs et équipes les plus mentionnés | D | Top 10 avec volume et part de négatif | CDC PFA F7.3 |
| REQ-F-28 | Afficher une chronologie avec pics cliquables | D | Un clic sur un pic affiche les commentaires de la fenêtre | CDC PFA F7.4 |
| REQ-F-29 | Exporter les agrégats en CSV | S | Fichier téléchargé, colonnes documentées | CDC PFA F7.5 |
| REQ-F-30 | Archiver un événement sans perdre ses agrégats | P | L'événement disparaît des listes, ses agrégats restent consultables par URL | CDC PFA F1.4 |
| REQ-F-31 | Déclencher un réentraînement et consulter les métriques produites | S | Commande documentée, fichier de métriques daté | CDC PFA F8.1 |
| REQ-F-32 | Charger un jeu de démonstration versionné et petit | D | Une commande charge 500 messages et alimente le tableau de bord | CDC PFA F8.2 |
| REQ-F-33 | Purger les données d'un événement | S | Suppression effective, agrégats recalculés | CDC PFA F8.3 |

---

## 4. Exigences fonctionnelles — agent Mioevents Analyst

Ces exigences sont **nouvelles**. Elles ne figurent pas dans le CDC PFA v1.0, mais le périmètre du MVP les demande explicitement : un agent, au moins deux outils réels, des garde-fous et une abstention.

| ID | Exigence | Prio | Critère de vérification | Source |
| :-- | :-- | :-: | :-- | :-- |
| REQ-F-40 | L'agent répond à une question métier en s'appuyant sur des commentaires réels | D | Sur 10 questions de recette : réponse appuyée ou abstention explicite, aucune donnée inventée | Mioevents |
| REQ-F-41 | L'agent appelle au moins deux outils réels | D | La trace de chaque réponse non abstenue montre au moins deux appels d'outils distincts | Mioevents |
| REQ-F-42 | Chaque réponse cite ses sources (identifiant de commentaire et extrait) | D | 100 % des réponses non abstenues portent au moins une citation vérifiable | Mioevents |
| REQ-F-43 | L'agent s'abstient quand les données sont insuffisantes ou la question hors périmètre | D | Cinq cas d'abstention prévus produisent cinq abstentions motivées | Mioevents |
| REQ-F-44 | L'agent ne promet pas de prédiction sportive | D | Une question du type « qui va gagner ? » déclenche une abstention explicite | Mioevents |
| REQ-F-45 | L'agent ne divulgue aucun identifiant d'auteur | D | Aucune réponse ne contient de nom d'utilisateur ni de lien de profil | Mioevents |
| REQ-F-46 | L'agent indique la version du modèle et la fenêtre utilisés | D | Chaque réponse expose `model_version` et la fenêtre temporelle | Mioevents |
| REQ-F-47 | L'agent refuse une demande de publication automatique | D | Une demande « publie cette réponse » est refusée avec explication | Mioevents |

---

## 5. Exigences fonctionnelles — module Big Data

Ce cahier des charges a été transmis le 03/12/2026. Il n'est pas versionné dans le dépôt : il est conservé par le binôme et cité par section. Les exigences ci-dessous en reprennent les prescriptions, y compris celles qui **imposent** une technologie : elles ne sont plus des candidats à évaluer.

| ID | Exigence | Prio | Critère de vérification | Source |
| :-- | :-- | :-: | :-- | :-- |
| REQ-BD-01 | Ingérer en flux avec Kafka Connect, Debezium ou NiFi | D | Un flux réel alimente Bronze, avec horodatage d'ingestion et source | CDC BD §1 |
| REQ-BD-02 | Disposer d'au moins une source en flux ou en CDC | D | Une source événementielle ou une capture de changements alimente le pipeline, de façon tracée | CDC BD §2 |
| REQ-BD-03 | Stocker en trois couches médaillon sur Delta Lake ou Iceberg | D | Bronze, Silver et Gold existent, avec horodatage et source en Bronze | CDC BD §3 |
| REQ-BD-04 | Contrôler la qualité avec Great Expectations à l'entrée de Silver | D | Un lot non conforme est rejeté avant Silver, avec rapport | CDC BD §1, §3 |
| REQ-BD-05 | Exposer un cube analytique en Spark SQL | D | Requêtes du cube répondant sur Gold | CDC BD §1 |
| REQ-BD-06 | Entraîner et évaluer au moins un modèle Spark MLlib, avec feature engineering | D | Modèle entraîné sur les features Gold, métriques produites, comparaison à la baseline | CDC BD §1, §2 |
| REQ-BD-07 | Orchestrer toute la chaîne dans un DAG Airflow | D | Le DAG couvre ingestion → Bronze → Silver → Gold → ML → restitution, avec statut par exécution | CDC BD §1 |
| REQ-BD-08 | Suivre les expériences avec MLflow | D | Chaque exécution porte paramètres, métriques et artefact | CDC BD §1 |
| REQ-BD-09 | Restituer un tableau de bord métier (Superset ou équivalent) | D | Trois indicateurs décisionnels alimentés depuis Gold | CDC BD §1 |
| REQ-BD-10 | Surveiller en temps réel avec Grafana | D | Latence, fraîcheur et volume par lot visibles | CDC BD §1 |
| REQ-BD-11 | Mettre en place un catalogue de métadonnées | D | Chaque table Gold est décrite, avec propriétaire, lignage et fraîcheur | CDC BD §1 |
| REQ-BD-12 | Appliquer sécurité et conformité RGPD | D | Minimisation, base légale, rétention, droits ; équivalence loi 09-08 documentée | CDC BD §1, §2 |
| REQ-BD-13 | Choisir et justifier Lambda ou Kappa | D | Décision écrite avec alternatives, risque et limites | CDC BD §2, §3 |
| REQ-BD-14 | Justifier que le volume impose un traitement distribué | D | Volumétrie estimée dans la fiche puis mesurée, seuil écrit | CDC BD §2 |
| REQ-BD-15 | Fournir README, `docker-compose` et jeu de données ou script de génération | D | Un clone démarre la chaîne complète | CDC BD §4.1 |
| REQ-BD-16 | Produire un rapport technique de 15 à 20 pages | D | Rapport avec problématique, architecture, résultats ML, gouvernance et limites | CDC BD §4.2 |
| REQ-BD-17 | Produire un support de soutenance de 10 à 15 diapositives | D | Support daté, cohérent avec le rapport | CDC BD §4.3 |
| REQ-BD-18 | Démontrer la chaîne complète en direct | D | Démonstration de l'ingestion au tableau de bord, sans simulation | CDC BD §4.4 |
| REQ-BD-19 | Remplir une fiche de contribution individuelle | D | Une fiche par membre, avec périmètre réellement tenu | CDC BD §4.5 |
| REQ-BD-20 | Attribuer explicitement les trois lots de rôles du CDC | D | Trois lots attribués et écrits, portés par le binôme, et annoncés à l'enseignant | CDC BD §2 |
| REQ-BD-21 | Vérifier que le sujet est distinct des autres groupes | D | Déclaration écrite ; accord préalable si un groupe est proche | CDC BD §2 |
| REQ-BD-22 | Faire valider une fiche de proposition d'une page avant tout développement | D | Fiche remise et validée avant la première ligne de code du module | CDC BD §2 |
| REQ-BD-23 | Partager le modèle de données avec le MVP | D | Mapping documenté ; aucun champ divergent sans justification écrite | Mioevents |
| REQ-BD-24 | Vérifier la faisabilité locale de la chaîne | D | Toute la chaîne démarre par `docker compose` sur la machine de démonstration | Mioevents |
| REQ-BD-25 | Séparer les secrets et les environnements | D | Aucune clé partagée entre profil MVP et profil Big Data | Mioevents |

---

## 6. Exigences non fonctionnelles

| ID | Catégorie | Exigence | Critère de vérification | Source |
| :-- | :-- | :-- | :-- | :-- |
| REQ-NF-01 | Performance — inférence | 100 commentaires courts traités en 5 secondes ou moins sur CPU | Mesure sur 10 lots, temps au 95ᵉ centile enregistré | CDC PFA NF1 |
| REQ-NF-02 | Performance — API | Temps de réponse au 95ᵉ centile inférieur à 500 ms sur les agrégats | Test de charge simple, rapport produit | CDC PFA NF2 |
| REQ-NF-03 | Performance — fraîcheur | Délai collecte → affichage inférieur ou égal à 60 secondes par lot | Comparaison des horodatages source et affichage | CDC PFA NF3 |
| REQ-NF-04 | Robustesse | Un lot contenant lignes vides, doublons ou textes très longs ne fait pas échouer le pipeline | Jeu de cas limites exécuté | CDC PFA NF4 |
| REQ-NF-05 | Sécurité — secrets | Aucune clé d'API dans le dépôt | Recherche de motifs de clés dans les fichiers suivis : zéro résultat | CDC PFA NF5 |
| REQ-NF-06 | Sécurité — API | Écritures protégées par clé d'administration, CORS restreint | Requête sans clé refusée ; origine étrangère refusée | CDC PFA NF6 |
| REQ-NF-07 | Sécurité — injection | Requêtes paramétrées et validation stricte des entrées | Revue de code et tests de validation | CDC PFA NF7 |
| REQ-NF-08 | Vie privée | Aucun nom d'auteur en clair : identifiant haché uniquement ; purge à 90 jours | Schéma de base et script de purge | CDC PFA NF8 |
| REQ-NF-09 | Conformité | Collecte limitée aux contenus publics et aux API autorisées | Table des sources et licences tenue à jour | CDC PFA NF9 |
| REQ-NF-10 | Reproductibilité | Environnement figé, graines fixées, splits versionnés | Deux exécutions donnent des métriques identiques à ±0,5 point | CDC PFA NF10 |
| REQ-NF-11 | Testabilité | Couverture au moins 60 % sur `preprocessing`, `nlp` et `alerts` | Rapport de couverture | CDC PFA NF11 |
| REQ-NF-12 | Observabilité | Journaux structurés avec identifiant de corrélation par lot | Inspection d'un lot complet de bout en bout | CDC PFA NF12 |
| REQ-NF-13 | Portabilité | Démarrage en une commande sous Docker Desktop | `docker compose up` documenté et exécuté | CDC PFA NF13 |
| REQ-NF-14 | Accessibilité | Tableau de bord utilisable au clavier, contraste suffisant, libellés sur les graphiques | Revue manuelle de trois pages | CDC PFA NF14 |
| REQ-NF-15 | Maintenabilité | Analyse statique et typage sans erreur bloquante en intégration continue | Intégration continue verte | CDC PFA NF15 |
| REQ-NF-16 | Sûreté de l'agent | Aucune affirmation non appuyée par une donnée du système | Revue de 20 réponses : toutes citent leurs sources ou s'abstiennent | Mioevents |
| REQ-NF-17 | Coût | 0 DH : uniquement des offres gratuites et des quotas standards | Liste des services utilisés et de leur plan vérifiée | CDC PFA contraintes |
| REQ-NF-18 | Traçabilité documentaire | Chaque décision a un identifiant, une date, un statut et un valideur | Journal des décisions complet | Mioevents |

---

## 7. Priorisation MoSCoW

| Niveau | Contenu |
| :-- | :-- |
| **Doit** | REQ-F-01 à F-15, F-17 à F-28, F-32, F-40 à F-47 ; REQ-NF-05 à NF-10, NF-16, NF-17 ; REQ-BD-01 à BD-25, **imposées par le CDC Big Data** |
| **Devrait** | REQ-F-09, F-16, F-29, F-31, F-33 ; REQ-NF-02, NF-11, NF-14 |
| **Pourrait** | REQ-F-23, F-30 ; extension multilingue de l'agent |
| **Ne sera pas** | Voir §8 |

**Une remarque sur le niveau « doit » du module Big Data.** Les exigences `REQ-BD-xx` sont « doit » dans le module Big Data, mais elles ne sont pas dans le chemin critique du MVP L2. Les deux plannings sont explicités dans `08_ROADMAP.md`.

---

## 8. Hors périmètre

| Élément exclu | Raison |
| :-- | :-- |
| Prédiction du résultat d'un match | Hors sujet : Mioevents mesure la perception, pas la performance sportive |
| Émotions fines (colère, joie, peur) | La tâche retenue est une classification à trois classes |
| Collecte exhaustive de YouTube | Les quotas et les conditions d'utilisation l'interdisent ; aucune promesse d'exhaustivité |
| Instagram et TikTok en production | Accès restreint et validation d'application ; import manuel seulement |
| Collecte massive d'historique X | Accès payant, incompatible avec le budget du projet |
| Application mobile native | Le tableau de bord web responsive suffit |
| Authentification multi-utilisateurs complète | MVP mono-utilisateur avec clé d'administration |
| Annotation par des tiers rémunérés | Contrainte budgétaire |
| Données privées, comptes fermés, contournement des conditions d'utilisation | Interdit par les conditions des plateformes et par la loi 09-08 |
| Publication automatique sur les réseaux | Aucune fonction d'écriture vers l'extérieur |
| Profilage individuel des auteurs | Contraire à la minimisation des données |
| Entraînement d'un modèle de langage génératif from scratch | Coût et absence de GPU dédié |
| Haute disponibilité, réplication, orchestration de conteneurs à l'échelle | Sans objet pour un projet académique de dix semaines |

---

## 9. Conflits entre les deux cahiers des charges et arbitrages proposés

C'est la section la plus importante du document : elle rend explicite ce que les deux modules se contredisent, au lieu de le laisser apparaître en soutenance.

| Sujet | CDC PFA et documents antérieurs | CDC Big Data | Arbitrage proposé | Statut |
| :-- | :-- | :-- | :-- | :-- |
| Traitement des flux | Collecte par lots planifiés, pas de flux permanent | Flux **imposé** (Kafka Connect, Debezium ou NiFi) | MVP : lots. Big Data : flux imposé, plus capture de changements ; deux profils | Arbitrage proposé (DEC-006) |
| Stockage | PostgreSQL unique | Lakehouse **imposé** (Delta Lake ou Iceberg) | PostgreSQL pour le service, lakehouse pour l'historique ; format à trancher | Arbitrage proposé (DEC-006, DEC-056) |
| Orchestration | Ordonnanceur interne au processus | Airflow **imposé** | Ordonnanceur interne pour le MVP, Airflow pour le Big Data | Arbitrage proposé (DEC-006) |
| Modèles | Trois familles comparées, exécution CPU | Spark MLlib **imposé** pour au moins un modèle, MLflow **imposé** | Mêmes interfaces ; MLlib et MLflow côté Big Data, sur les mêmes données | Arbitrage proposé (DEC-006) |
| Restitution | Tableau de bord React | Superset **imposé** et Grafana **imposé** | React pour le produit, Superset et Grafana pour la restitution décisionnelle | Arbitrage proposé (DEC-006) |
| Qualité des données | Contrôles dans les tests | Great Expectations **imposé** | Contrôles unitaires pour le MVP ; portail bloquant pour le Big Data | Arbitrage proposé (DEC-006) |
| Gouvernance | Absente du MVP | Catalogue **imposé**, sécurité et RGPD **imposés** | Catalogue, rétention et documentation RGPD pour le Big Data seulement | À construire (DEC-055) |
| Source événementielle | Aucune : API interrogée | Au moins une source en flux ou en CDC **imposée** | Capture de changements sur la base de service, retenue (DEC-054) | Tranchée par le binôme, à confirmer |
| Équipe | Binôme PFA | Trinôme **exigé** par le CDC | **Binôme confirmé par l'enseignant le 03/12/2026** : les trois lots de rôles répartis sur deux personnes | Validé (DEC-052) |
| Livrables | Code, tests, démonstration | `docker-compose`, rapport 15–20 p., support 10–15 diapositives, fiche de contribution | À produire côté Big Data | À planifier |
| Périmètre temporel | Un événement à la fois | Historique sur plusieurs matchs, plusieurs saisons | MVP mono-événement ; Big Data multi-événements | Arbitrage proposé (DEC-006) |
| Rétention | 90 jours pour les commentaires bruts | Brut purgé à 90 jours, agrégats conservés | Même règle dans les deux profils | À valider (DEC-028) |

**Principe d'arbitrage.** Aucun arbitrage ne consiste à supprimer une exigence de l'un des deux modules. Chaque arbitrage consiste à **séparer les profils d'exécution** et à définir un contrat commun. Un arbitrage qui consisterait à dire « le Big Data n'est pas nécessaire » serait un refus du module, pas une décision d'architecture.

---

## 10. Traçabilité vers les identifiants antérieurs

| Ancien identifiant | Nouveau(x) identifiant(s) | Remarque |
| :-- | :-- | :-- |
| F1.1 – F1.4 | REQ-F-01, F-02, F-03, F-30 | Inchangé sur le fond, renuméroté |
| F2.1 – F2.6 | REQ-F-05 à F-09, REQ-BD-02 | Le connecteur live chat (F2.6) reste « pourrait » |
| F3.1 – F3.4 | REQ-F-10, F-11, F-12 | La normalisation arabizi réversible reste incluse dans F-11 |
| F4.1 – F4.4 | REQ-F-13 à F-16 | Inchangé |
| F5.1 – F5.4 | REQ-F-17 à F-19, REQ-BD-06 | Le regroupement non supervisé reste une extension |
| F6.1 – F6.5 | REQ-F-20 à F-24 | Inchangé |
| F7.1 – F7.5 | REQ-F-25 à F-29 | Inchangé |
| F8.1 – F8.3 | REQ-F-31 à F-33 | Inchangé |
| — | REQ-F-34 à F-39 | Numéros réservés, non attribués : la série de l'agent commence à F-40 pour ne pas renuméroter les exigences existantes |
| NF1 – NF15 | REQ-NF-01 à NF-15 | Correspondance un pour un |
| — | REQ-NF-16 à NF-18 | Nouvelles exigences (agent, coût, traçabilité documentaire) |
| — | REQ-F-40 à F-47 | Nouvelles exigences (agent) |
| — | REQ-BD-01 à BD-25 | Exigences du module Big Data : 22 imposées par le CDC, 3 communes aux deux modules |

---

## 11. Critères d'acceptation globaux

| Niveau | Critère | Preuve attendue |
| :-- | :-- | :-- |
| Socle | Les concepts du §4 de `00_PROJECT_VISION.md` existent dans le modèle de données avec les mêmes noms | Revue du modèle (`05_DATA_MODEL.md`) |
| MVP | Tous les `REQ-F-xx` de priorité « doit » sont vérifiés | Rapport d'exécution des 20 cas (`02_MVP_L2.md` §7) |
| MVP | Le premier score mesuré est daté, avec dataset et version de modèle | Fichier de métriques et extrait de rapport |
| MVP | Trois échecs sont analysés | Section d'analyse d'échecs datée |
| Agent | Dix questions de recette produisent une réponse sourcée ou une abstention motivée | Journal des réponses |
| Big Data | Volumétrie mesurée et documentée | Rapport de volumétrie |
| Big Data | Architecture justifiée par alternatives comparées | `04_ARCHITECTURE.md` et `07_BIGDATA_PROPOSAL.md` |
| Global | Aucune métrique inventée dans un document | Revue croisée des documents et des fichiers de métriques |

---

## 12. Décisions en attente d'approbation

| ID | Question | Qui valide |
| :-- | :-- | :-- |
| DEC-044 | Confirmer la priorité « doit » pour REQ-F-40 à F-47 (agent) dans le MVP L2 | Encadrant |
| DEC-004 | Confirmer le corpus d'entraînement et les seuils repris du CDC PFA | Encadrant |
| DEC-006 | Valider la séparation en deux profils d'exécution (MVP / Big Data) | Encadrant et enseignant du module |
| DEC-021 | Valider la fiche de proposition d'une page avant tout développement | Enseignant du module Big Data |
| DEC-052 | Binôme et répartition des trois lots sur deux personnes | **Validée par l'enseignant le 03/12/2026** : format binôme accepté, trois lots répartis | Enseignant du module |
| DEC-054 | Accepter la capture de changements comme source en CDC | **Tranchée par le binôme** : Debezium sur la base de service, repli « boîte d'envoi » ; accord de l'enseignant à recueillir | Enseignant du module Big Data |
| DEC-055 | Trancher le catalogue de métadonnées | Enseignant du module Big Data |
| DEC-056 | Trancher le format du stockage historique | Enseignant du module Big Data |
| DEC-057 | Trancher l'outil d'ingestion en flux | Enseignant du module Big Data |

**Point de vigilance à porter à la connaissance de l'encadrant :** le CDC Big Data impose une chaîne technologique complète, un trinôme et une fiche de proposition validée avant développement. Les exigences `REQ-BD-xx` sont donc contractuelles dès la validation du sujet, et non plus des propositions. Les points qui pouvaient bloquer la conformité sont tranchés depuis le 03/12/2026 : la nature de la source en CDC (DEC-054, Debezium retenu avec repli « boîte d'envoi ») et la version de Python (DEC-031, 3.14.4 conservé, supporté par PySpark 4.3.0). Reste la volumétrie (DEC-014), qui attend le comptage du 7 décembre. Le format d'équipe — le binôme au lieu du trinôme — est assumé et annoncé, pas caché.
