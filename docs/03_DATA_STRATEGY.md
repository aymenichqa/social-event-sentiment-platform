# 03 — Stratégie de données de Mioevents

**Projet :** Mioevents
**Document :** 03_DATA_STRATEGY
**Version :** 1.0 — proposition de référence
**Date :** 03/12/2026
**Rédaction :** Ihssane Moutchou, Aymen Ichqarrane
**Encadrant :** Larhlimi Abderrahim — **Établissement :** EMSI
**Statut :** proposition à valider (voir §12)

---

## 1. Ce que ce document tranche et ce qu'il ne tranche pas

Il tranche quatre choses : **quelles données** on utilise, **à quoi elles servent**, **comment on les collecte** et **ce qu'on refuse de faire**. Il ne tranche pas la volumétrie réelle : celle-ci doit être **mesurée** (§5), et tant qu'elle ne l'est pas, aucun chiffre de volume ne doit apparaître dans un rapport comme s'il avait été observé.

Trois catégories de données coexistent dans Mioevents, et les confondre est l'erreur la plus coûteuse du projet :

| Catégorie | Nature | Usage | Peut servir à entraîner ? |
| :-- | :-- | :-- | :-- |
| **Corpus annoté public** | Textes étiquetés, licence explicite | Entraînement, développement, test officiel | Oui |
| **Corpus football maison** | Commentaires réels, annotés par l'équipe | Adaptation au domaine et test final par match | Oui, après annotation et calcul d'accord |
| **Commentaires collectés non étiquetés** | Commentaires réels, sans étiquette | Inférence, analyse, tableau de bord | **Non** |

La troisième ligne est celle qui protège tout le reste : un commentaire collecté n'est pas une donnée d'entraînement. Il devient une donnée d'entraînement seulement après annotation et mesure d'accord entre annotateurs.

---

## 2. Inventaire des sources

| # | Source | Langue et script | Taille | Classes | Licence | Rôle dans Mioevents | Statut |
| :-: | :-- | :-- | :-- | :-: | :-- | :-- | :-- |
| D1 | AfriSenti, piste darija (`ary`) | Darija, arabe **et** latin | 5 584 / 1 216 / 2 962 | 3 | CC-BY-4.0 | **Entraînement principal** et test officiel | Vérifiée |
| D2 | MSAC | Darija, arabe | 2 000 | 2 | À confirmer | Apport de masse positive et négative | À vérifier |
| D3 | DarijaReviews | Darija, mixte | 851 (456 / 273 / 122), 11 thèmes | 3 | À confirmer | Robustesse arabizi, domaine non sportif | Composition vérifiée, licence à vérifier |
| D4 | UMSAB (miroir multilingue) | AR, FR, EN et autres | ~3 030 par langue | 3 | À confirmer | Évaluation multilingue comparée | Taille et classes vérifiées |
| D5 | TweetEval, sentiment | Anglais | 45 k / 5 k / 50 k | 3 | Conditions de la campagne | Comparaison secondaire en anglais | Vérifiée |
| D6 | SemEval-2017 tâche 4 A, arabe | Arabe standard et dialectes | ~10 k | 3 | Conditions de la campagne | Comparaison secondaire | Vérifiée |
| D7 | MTCD | Darija | Corpus de classification thématique | Thèmes | À vérifier | Appui éventuel au module sujets | À vérifier |
| D8 | Allociné | Français | 200 k (160 / 20 / 20) | 2 | Recherche | **Écarté** : deux classes seulement | Vérifiée |
| D9 | **Corpus football maison** | Darija (arabe et arabizi), FR, EN, mixte | **1 200 à 1 500 visés** | 3 | Produit par l'équipe, CC-BY-4.0 pour les annotations, textes non redistribués | **Adaptation au domaine et test final par match** | À produire |
| D10 | Données synthétiques | Toutes | Variable | 3 | Produit par l'équipe | Démonstration et tests uniquement | À produire |
| D11 | Chronologies de match | Structuré | 15 à 25 faits par match | — | Saisie manuelle ou API sportive | Corrélation pics ↔ faits de match | À produire |

**Une source écartée, et pourquoi elle l'est.** Allociné est un corpus solide, mais binaire : l'utiliser pour une tâche à trois classes obligerait soit à jeter les avis nuancés, soit à inventer une classe neutre. Les deux options sont mauvaises. Il reste donc hors du chemin principal.

**Une source qui reste « à vérifier » après la soutenance, et ce que cela implique.** Pour MSAC, DarijaReviews et UMSAB, la licence n'a pas été confirmée sur la source primaire. Elles ne peuvent donc pas porter les métriques principales. Elles servent de tests de robustesse secondaires, et la mention « licence à confirmer » doit apparaître dans le rapport à côté de chaque chiffre qui en provient.

---

## 3. Collecte : ce qui est réellement accessible

| Plateforme | Ce qui est accessible | Contrainte mesurée | Coût | Décision |
| :-- | :-- | :-- | :-- | :-- |
| **YouTube Data API v3** | Commentaires de vidéos publiques, réponses, chat en direct | Quota par défaut de 10 000 unités par jour ; lecture de fils de commentaires à 1 unité ; recherche dans un compartiment séparé de 100 appels par jour ; chat en direct à 5 unités ; réinitialisation à minuit, heure du Pacifique | Gratuit dans le quota | **Source principale** |
| X (Twitter) | Publications récentes | Accès payant à l'usage, quotas stricts, conditions de rediffusion restrictives | Élevé | Secondaire, hors chemin critique |
| Instagram | Contenus publics avec compte professionnel | Revue d'application, permissions spécifiques, pas de recherche libre par mot-dièse | Gratuit mais bloquant | Hors production, import manuel seulement |
| TikTok | Contenus publics de recherche | Réservée à des chercheurs éligibles | Gratuit mais non garanti | Hors périmètre |
| **Base de service (capture de changements)** | Chaque commentaire écrit par le produit | Ne capte que ce que le produit a déjà écrit ; aucune donnée privée | Nul | **Source en CDC** — exigée par le CDC Big Data §2 |
| **Import CSV** | Tout export autorisé | Aucune contrainte technique | Nul | **Source de première classe** |

**Conséquence de conception, et c'est la décision la plus importante de ce document.** La collecte est abstraite derrière une interface de connecteur, avec au moins trois implémentations : fichier CSV, YouTube et rejeu d'un fichier horodaté. Le pipeline ne doit **jamais** dépendre d'une API pour fonctionner. Sinon, le jour de la soutenance, une panne de quota devient une panne de démonstration.

**Ce que nous ne promettons pas.** Nous ne promettons pas une collecte exhaustive : les quotas, les conditions d'utilisation et la disponibilité des vidéos l'interdisent. Nous promettons une collecte **documentée** : pour chaque lot, la source, la fenêtre, le volume et les erreurs sont enregistrés.

**Une exigence que Mioevents ne satisfait pas naturellement.** Le CDC du module Big Data exige **au moins une source en flux ou en CDC**. L'API YouTube est interrogée périodiquement : ce n'est pas un flux, et l'appeler « flux » serait faux. La source en CDC retenue est donc la **capture de changements sur la base de service** : chaque commentaire collecté est écrit par le produit, puis capturé et propagé vers la couche brute. C'est un vrai CDC, il ne dépend pas du quota, et il est démontrable en insérant une ligne. Le détail et les options écartées sont dans `07_BIGDATA_PROPOSAL.md` §5.

**Volumétrie : estimation puis mesure, jamais l'une pour l'autre.** Le CDC demande une volumétrie **estimée** dans la fiche de proposition, et le rapport demande des valeurs **mesurées**. Les deux vivent donc côte à côte : une estimation datée, avec sa méthode et ses hypothèses, puis une mesure datée, avec sa commande. Le détail est dans `07_BIGDATA_PROPOSAL.md` §7.

---

## 4. Rôles des jeux de données

| Jeu | Rôle | Règle |
| :-- | :-- | :-- |
| AfriSenti `ary` (entraînement) | Apprendre la tâche à trois classes en darija | Aucun match du test football n'y figure |
| AfriSenti `ary` (test officiel) | Publier la métrique principale comparable à la littérature | Utilisé une fois, jamais pour choisir un modèle |
| Corpus football (adaptation) | Apprendre le vocabulaire du match | Séparé par match, jamais mélangé au test |
| Corpus football (test final) | Mesurer la généralisation à un match jamais vu | Au moins deux matchs entiers, aucun commentaire dans l'entraînement |
| UMSAB | Comparer la performance entre langues | Métrique secondaire, jamais la métrique principale |
| MSAC, DarijaReviews | Tester la robustesse | Résultats annexes, licence signalée |
| Synthétique | Démontrer et tester le code | Jamais dans une métrique publiée, toujours étiqueté |
| Non étiqueté | Analyser et alimenter le tableau de bord | Jamais utilisé pour entraîner |

**Découpage et fuite.** Le découpage est stratifié par classe, **groupé par événement** pour le corpus football, et précède toute déduplication par empreinte du texte normalisé. Un contrôle automatique échoue si l'intersection des empreintes entre entraînement et test n'est pas vide. C'est une exigence de méthode, et c'est aussi la première cause de score artificiellement élevé dans ce type de projet.

---

## 5. Volumétrie : mesurer, pas estimer

### 5.1 Ce que l'on doit mesurer avant de dimensionner

| Grandeur | Méthode de mesure | Unité | Valeur |
| :-- | :-- | :-- | :-- |
| Commentaires par vidéo | Compter les fils et les réponses sur trois vidéos, deux matchs | commentaires | à mesurer |
| Commentaires par match, toutes sources | Somme des lots d'un match réel | commentaires | à mesurer |
| Octets par commentaire | Taille moyenne du texte brut et du payload conservé | octets | à mesurer |
| Part de darija, d'arabizi et de français | Échantillon aléatoire de 300 commentaires, comptage manuel | pourcentage | à mesurer |
| Pics par match | Compter les fenêtres qui dépassent le seuil | fenêtres | à mesurer |
| Volume d'une saison | Nombre de matchs suivis multiplié par la moyenne mesurée | commentaires | à mesurer |
| Débit de collecte | Commentaires récupérés par minute, dans la limite du quota | commentaires / minute | à mesurer |

**Règle stricte.** Aucune de ces valeurs ne peut être remplie par une estimation, même « réaliste ». Un tableau de dimensionnement rempli de chiffres plausibles est plus dangereux qu'un tableau vide : il donne l'illusion d'une mesure et il est indéfendable en soutenance.

### 5.2 Comment on mesure, concrètement

1. Choisir trois vidéos publiques d'un même match, dont une avec beaucoup de commentaires et une avec peu.
2. Compter les commentaires de premier niveau et les réponses séparément, et noter la date et l'heure du comptage.
3. Compter les octets du texte brut et du payload conservé, séparément.
4. Tirer un échantillon aléatoire de 300 commentaires, classer manuellement la langue et le script, et calculer les parts avec leur intervalle.
5. Refaire la mesure sur un deuxième match, et publier les deux mesures, pas seulement la plus flatteuse.
6. Consigner la commande et la date dans le rapport de volumétrie.

Un volume mesuré sur un seul match n'est pas un volume de saison. Une extrapolation doit être écrite comme une extrapolation, avec sa méthode et sa marge.

---

## 6. Qualité des données

Les contrôles ci-dessous sont des **propositions** : ils ne sont pas encore implémentés, et le portail de qualité n'est pas installé.

| Contrôle | Règle | Sur quel lot | Comportement |
| :-- | :-- | :-- | :-- |
| Texte non vide | `text_raw` non vide après nettoyage | Chaque lot | Ligne marquée puis exclue des métriques |
| Empreinte unique | `content_hash` unique en base | Chaque lot | Rejet du doublon, comptage |
| Langue connue | `lang` dans l'ensemble autorisé | Chaque lot | Ligne marquée `mixed` par défaut |
| Sentiment autorisé | `sentiment` dans les trois classes | Chaque lot | Ligne rejetée du lot |
| Confiance bornée | `confidence` dans `[0,1]` | Chaque lot | Ligne rejetée du lot |
| Horodatage cohérent | `published_at` non futur, non antérieur à l'événement | Chaque lot | Ligne signalée |
| Volume minimal | Au moins 20 commentaires analysés par fenêtre publiée | Chaque fenêtre | Fenêtre non publiée |
| Taux d'invalidité | Au plus 5 % de lignes invalides par lot | Chaque lot | Lot rejeté et tracé |
| Absence de fuite | Intersection d'empreintes entraînement / test vide | Chaque version de jeu | Publication bloquée |
| Part de classes | Aucune classe sous 5 % dans le test publié | Chaque version de test | Version signalée |

**Pourquoi un portail bloquant plutôt qu'un simple test.** Un test vérifie un comportement connu ; un portail vérifie une propriété sur des données qui changent. Le MVP peut se contenter de tests ; le module Big Data, non, parce que les lots y sont plus nombreux et moins regardés.

---

## 7. Annotation du corpus football

| Étape | Règle |
| :-- | :-- |
| Échantillonnage | Par match, par source et par langue, pour éviter la sur-représentation d'un fil |
| Guide | Une page : définitions des trois classes, douze exemples frontières, règle pour l'ironie, pour la négation (`ماشي زوين`), pour les messages informatifs (`المباراة 20h` → neutre) |
| Pré-annotation | Modèle de référence pour pré-remplir, **toujours revu** par un humain, jamais accepté tel quel |
| Annotateurs | Deux annotateurs indépendants sur 100 % du corpus |
| Accord | Calcul par lot de 200 ; cible au moins 0,60 ; sinon révision du guide |
| Arbitrage | Désaccords résolus par discussion ; si irréductibles, troisième annotateur ; sinon exclusion documentée |
| Outil | Outil d'annotation avec taxonomie versionnée dans `configs/` |
| Versionnage | Une fiche de dataset par version : date, nombre de lignes, accord, répartition des classes, empreinte |

**Le point d'honnêteté.** Un accord de 0,60 n'est pas un bon accord : c'est le seuil en dessous duquel le corpus n'est pas utilisable. Il doit être présenté comme un seuil de travail, pas comme un résultat flatteur.

---

## 8. Cadre légal, vie privée et rétention

| Sujet | Règle appliquée |
| :-- | :-- |
| Conditions d'utilisation | API officielles uniquement, aucun contournement ; conditions archivées par source |
| Redistribution | **Aucun texte brut versionné** : identifiants, empreintes et statistiques agrégées seulement |
| Données personnelles | Aucun nom d'auteur en clair ; identifiant haché avec sel ; aucun profilage individuel |
| Cadre légal | Loi 09-08 sur la protection des données personnelles, principe de minimisation |
| Rétention | 90 jours pour les commentaires bruts, agrégats conservés sans limite ; script de purge |
| Suppression à la source | Un commentaire supprimé peut être purgé à la resynchronisation ; les agrégats restent valides |
| Biais | Le corpus reflète une population connectée : mention explicite dans les limites du rapport |
| Mineurs | Aucune analyse individuelle ; aucune donnée de profil ; pas de ciblage |

**Une limite à écrire noir sur blanc.** Le corpus ne représente pas « l'opinion des supporters ». Il représente l'opinion de ceux qui commentent, sur une plateforme, dans une langue et à une heure données. Cette phrase doit apparaître dans le rapport final, pas seulement dans ce document.

---

## 9. Limites linguistiques

| Limite | Effet | Ce que l'on fait |
| :-- | :-- | :-- |
| Orthographe darija non standardisée | Un même mot s'écrit de plusieurs façons | Double représentation brut / normalisé, normalisation versionnée |
| Arabizi à conventions variables | La translittération automatique détruit de l'information | Traiter l'arabizi comme une modalité, pas comme du bruit |
| Code-switching massif | Un classifieur monolingue échoue | Modèle multilingue ou normalisation commune, ou les deux |
| Domaine football | « L'arbitre nous a volés » n'est interprétable qu'avec le contexte | Corpus spécialisé et lexique métier |
| Textes très courts | « 😡 » seul n'a pas de contenu exploitable | Seuil minimal, marquage et exclusion des métriques |
| Ironie | « Bravo l'arbitre » peut être négatif | Catégorie d'erreur documentée, pas de prétention à la résoudre |
| Dialectes non marocains | Un commentaire égyptien ou algérien n'est pas couvert | Marquage `mixed` ou exclusion documentée |

---

## 10. Ce que nous refusons de faire

- Stocker un nom d'utilisateur en clair.
- Versionner un texte brut de commentaire.
- Utiliser des commentaires non étiquetés comme données d'entraînement.
- Présenter une donnée synthétique comme réelle.
- Contourner les conditions d'utilisation d'une plateforme.
- Collecter des contenus privés ou provenant de comptes fermés.
- Publier un chiffre dont la licence de la source n'est pas confirmée sans le signaler.
- Publier un volume estimé comme un volume mesuré.
- Utiliser le jeu de test pour choisir un modèle.
- Profiler un auteur individuellement.

---

## 11. Traçabilité et manifeste de dataset

Chaque version de jeu de données porte un manifeste, versionné, qui contient :

| Champ | Contenu |
| :-- | :-- |
| `name` | Nom du jeu |
| `version` | Version datée |
| `license` | Licence exacte, avec le statut « confirmée » ou « à confirmer » |
| `rows` | Nombre de lignes par split |
| `sha256` | Empreintes des fichiers de split |
| `kappa` | Accord inter-annotateurs, pour le corpus maison |
| `classes` | Répartition des classes |
| `created_at` | Date de création |
| `created_by` | Auteur de la version |
| `notes` | Limites connues de cette version |

Le manifeste ne contient **jamais** le texte des commentaires. C'est la pièce qui permet de dire, en soutenance, sur quelle donnée exacte un chiffre a été produit.

---

## 12. Décisions en attente d'approbation

| ID | Question | Qui valide |
| :-- | :-- | :-- |
| DEC-004 | Confirmer AfriSenti comme corpus d'entraînement principal et le corpus football comme test final | Encadrant |
| DEC-025 | Autoriser la collecte réelle sur YouTube avec le quota standard, sur une seule vidéo par match | Encadrant |
| DEC-026 | Fixer la taille minimale acceptable du corpus football (800 ou 1 200 annotations) | Encadrant |
| DEC-027 | Confirmer l'usage secondaire de MSAC et DarijaReviews, avec licence à vérifier | Encadrant |
| DEC-028 | Valider la politique de rétention à 90 jours pour les commentaires bruts | Encadrant |
| DEC-029 | Trancher le sort des commentaires dont la langue n'est pas couverte | Encadrant |
| DEC-030 | Confirmer le seuil d'accord inter-annotateurs à 0,60 | Encadrant |

**Question ouverte à porter au responsable :** dans le cas où la licence de MSAC ou de DarijaReviews ne serait pas confirmée avant la soutenance, doit-on les retirer complètement des résultats, ou les conserver en annexe avec la mention explicite « licence non confirmée » ? Les deux options sont défendables ; la seconde est plus honnête, la première est plus prudente.
