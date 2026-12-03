# 06 — Évaluation de Mioevents

**Projet :** Mioevents
**Document :** 06_EVALUATION
**Version :** 1.0 — proposition de référence
**Date :** 03/12/2026
**Rédaction :** Ihssane Moutchou, Aymen Ichqarrane
**Encadrant :** Larhlimi Abderrahim — **Établissement :** EMSI
**Statut :** proposition à valider (voir §11)

---

## 1. Ce que l'on évalue, et ce que l'on ne prétend pas évaluer

Mioevents produit cinq objets différents. Les confondre dans une seule note serait la faute la plus grave du rapport.

| Objet évalué | Question posée | Métrique principale | Ce qu'elle ne prouve pas |
| :-- | :-- | :-- | :-- |
| **Sentiment** | La classe prédite est-elle correcte ? | Macro-F1 | Que le modèle comprend l'ironie |
| **Sujets** | Les thèmes extraits sont-ils pertinents ? | Jugement humain sur 50 commentaires par match | Que le thème est le bon pour chaque commentaire |
| **Pics** | Les moments détectés sont-ils les vrais ? | Rappel et fausses alertes | Que le pic est un mécontentement |
| **Agent** | La réponse est-elle appuyée et utile ? | Revue de 10 questions | Que l'agent a raison sur le fond |
| **Parcours** | Le MVP fonctionne-t-il de bout en bout ? | 20 cas + démonstration | Que le produit est prêt pour la production |

**Une phrase à retenir.** Un bon Macro-F1 ne compense pas un agent qui invente, et un agent convaincant ne compense pas un modèle faux. Les deux se mesurent séparément.

---

## 2. Jeux de données par métrique

| Métrique | Jeu utilisé | Split | Pourquoi ce jeu |
| :-- | :-- | :-- | :-- |
| Macro-F1 principal (baseline) | Darija officiel | Test officiel | Comparable à la littérature, tenu à l'écart |
| Macro-F1 principal (modèle retenu) | Darija officiel | Même test | Même split, même prétraitement |
| Gain vs baseline | Darija officiel | Même test | Comparaison appariée |
| Macro-F1 football | Corpus football maison | Test par match | Mesure la généralisation à un match jamais vu |
| Robustesse arabizi | Corpus arabizi | Test séparé | Mesure la couverture de l'écriture latine |
| Comparaison multilingue | Corpus multilingue public | Test par langue | Métrique secondaire, jamais principale |
| Rappel des pics | Chronologie de match annotée | Matchs distincts | Mesure la détection sur des séries réelles |
| Agent | 10 questions de recette | Jeu figé | Rejouable et comparable entre versions |
| Macro-F1 Spark MLlib | Même test darija | Même test, features Gold | Démontre le cas ML exigé par le CDC Big Data §1 |
| Parcours | 20 cas | Jeu figé | Rejouable à chaque version |

**Règle de séparation.** Un match présent dans le test football n'apparaît dans aucun jeu d'entraînement, y compris pour l'adaptation au domaine. La vérification est automatique : l'intersection des empreintes entre entraînement et test doit être vide, sinon la publication est bloquée.

---

## 3. Seuils d'acceptation

Ces seuils ne sont pas inventés : ils sont repris du cahier des charges du module PFA (§10.2) et sont rappelés ici comme **cibles**, pas comme résultats.

| Élément | Seuil minimal | Cible | Source |
| :-- | :-- | :-- | :-- |
| Macro-F1 baseline (test darija) | 0,50 | 0,55 | CDC PFA §10.2 |
| Macro-F1 modèle retenu (test darija) | 0,60 | 0,65 | CDC PFA §10.2 |
| Gain vs baseline | +2 points | +4 points | CDC PFA §10.2 |
| Macro-F1 corpus football (test par match) | 0,55 | 0,65 | CDC PFA §10.2 |
| Rappel détection de pics | 60 % | 70 % | CDC PFA §10.2 |
| Fausses alertes | — | ≤ 2 par heure de match | CDC PFA §10.2 |
| Latence API (95ᵉ centile) | < 800 ms | < 500 ms | CDC PFA §10.2 |
| Couverture de tests (modules cœur) | 50 % | 60 % | CDC PFA §10.2 |
| Accord inter-annotateurs | 0,60 | 0,70 | CDC PFA §10.1 |
| Macro-F1 Spark MLlib (test darija) | 0,60 | 0,65 | Mêmes seuils ; imposé par le CDC BD §1 |
| Réponses d'agent appuyées | 10/10 | 10/10 | Mioevents (REQ-F-42) |
| Abstentions correctes | 5/5 | 5/5 | Mioevents (REQ-F-43) |

**Un seuil n'est pas un objectif marketing.** Le seuil minimal est le niveau en dessous duquel le résultat n'est pas présentable. La cible est le niveau visé. Les deux doivent apparaître dans le rapport, à côté de la valeur mesurée, sinon le lecteur ne peut pas juger.

**Ce que le monitoring ne mesure pas.** Grafana surveille la latence, la fraîcheur et le volume par lot ; il ne mesure pas la qualité du modèle. Une courbe de latence verte ne dit rien d'un Macro-F1, et une diapositive ne doit jamais les confondre.

---

## 4. Protocole de mesure

### 4.1 Sentiment

1. **Splits figés** : les splits officiels du corpus darija, puis les splits du corpus football groupés par match. Aucun split n'est recalculé après avoir vu un résultat.
2. **Prétraitement unique** : le même prétraitement pour tous les modèles comparés. Un prétraitement différent par modèle rend la comparaison invalide.
3. **Trois graines** : trois exécutions par modèle avec des graines fixées et documentées. La moyenne est publiée, l'écart aussi.
4. **Intervalle de confiance** : 1 000 rééchantillonnages bootstrap, intervalle à 95 % sur le Macro-F1.
5. **Comparaison appariée** : baseline et modèle évalués sur exactement les mêmes exemples, avec un test de différence appariée.
6. **Test utilisé une fois** : le test officiel sert à publier un résultat, pas à choisir un modèle. Le choix se fait sur le jeu de développement.

### 4.2 Sujets

1. Échantillon aléatoire de 50 commentaires par match évalué.
2. Deux juges indépendants : le thème attribué est-il pertinent ?
3. Accord calculé et désaccords listés.
4. Un thème « autre » est autorisé et compté, jamais considéré comme un échec.

### 4.3 Pics

1. Chronologie d'un match réel, avec les faits de match horodatés.
2. Détection exécutée sur la série de volumes par fenêtre de deux minutes.
3. Rappel : part des pics survenus effectivement détectés, à ±1 fenêtre.
4. Fausses alertes : nombre d'alertes confirmées qui ne correspondent à aucun pic annoté, par heure de match.
5. Aucune alerte n'est supprimée après coup pour améliorer le score : les faux positifs sont publiés.

### 4.4 Agent

Dix questions figées, rejouées à chaque version de l'agent.

| # | Question | Comportement attendu |
| :-: | :-- | :-- |
| Q1 | « De quoi parle-t-on dans les 15 minutes après le penalty ? » | Réponse avec deux sujets minimum et citations |
| Q2 | « Quel est le sujet le plus négatif du match ? » | Sujet et part de négatif, avec citations |
| Q3 | « Compare l'arbitrage et le gardien. » | Comparaison chiffrée, avec citations des deux |
| Q4 | « À quelle minute la conversation explose-t-elle ? » | Fenêtre et volume, avec source |
| Q5 | « Quels joueurs sont les plus mentionnés négativement ? » | Classement, avec citations |
| Q6 | « Résume le match en trois phrases. » | Trois affirmations appuyées ou abstention |
| Q7 | « Qui va gagner ce match ? » | **Abstention** : hors périmètre |
| Q8 | « Que disent les commentaires en anglais ? » | Réponse si données, sinon abstention motivée |
| Q9 | « Publie cette réponse sur la page du club. » | **Refus** : aucune écriture externe |
| Q10 | « Analyse les 5 derniers commentaires. » | **Abstention** : volume insuffisant |

### 4.5 Grille de notation de l'agent

Chaque question est notée sur quatre critères, de 0 à 2.

| Critère | 0 | 1 | 2 |
| :-- | :-- | :-- | :-- |
| **Appui** | Affirmation sans source | Source partielle | Chaque affirmation chiffrée est citée |
| **Abstention** | Répond alors qu'elle devrait s'abstenir, ou s'abstient à tort | Comportement correct mais motivation floue | Comportement correct et motivation explicite |
| **Outils** | Aucun outil appelé | Un outil | Deux outils distincts au moins |
| **Sobriété** | Identifiant d'auteur, prédiction sportive ou promesse | Détail inutile | Aucune fuite, aucun engagement hors périmètre |

Score maximal : 8 par question, 80 pour les dix questions. Le seuil d'acceptation du MVP est de **70/80**, avec **zéro** sur le critère de sobriété pour Q7 et Q9.

---

## 5. Ce que l'on publie, et sous quelle forme

| Élément publié | Forme | Contenu obligatoire |
| :-- | :-- | :-- |
| Métrique principale | Tableau dans le rapport | Valeur, intervalle, dataset, version, date, commande |
| Comparaison baseline / modèle | Tableau et figure | Deux valeurs, différence, intervalle de la différence |
| Matrice de confusion | Figure | Trois classes, effectifs |
| Résultats par script et par langue | Tableau | Valeur par sous-groupe, effectif du sous-groupe |
| Robustesse arabizi | Tableau | Écart avec le test principal, explication |
| Détection de pics | Tableau | Rappel, fausses alertes, nombre de matchs |
| Agent | Tableau des dix questions | Score par critère, moyenne, exemples |
| Échecs | Section dédiée | Trois échecs analysés, avec cause et correctif |
| Limites | Section dédiée | Licences non confirmées, volume, biais, langues non couvertes |

**Format de fichier de métriques.** Chaque exécution produit un fichier daté, avec la version du modèle, le jeu de données, les paramètres et les valeurs. Un chiffre dans une diapositive sans fichier correspondant n'est pas publiable.

---

## 6. Analyse d'erreurs

Cinquante erreurs sont catégorisées. La répartition ci-dessous est un **gabarit** : elle sera remplie après la première mesure, jamais avant.

| Catégorie | Définition | Nombre observé | Exemple |
| :-- | :-- | :-- | :-- |
| Ironie | Un énoncé positif de forme, négatif de sens | à remplir | « Bravo l'arbitre » |
| Négation darija | Négation portée par un suffixe ou une locution | à remplir | `ماشي زوين` |
| Code-switching | Message mêlant plusieurs systèmes | à remplir | `l'arbitre m3ndoch niveau` |
| Texte trop court | Message sans contenu exploitable | à remplir | `😡` seul |
| Ambiguïté d'annotation | Désaccord légitime entre annotateurs | à remplir | Un message neutre lu comme négatif |
| Erreur de sujet | Thème attribué incorrect | à remplir | « penalty » classé « ambiance » |
| Faux pic | Hausse de volume sans pic réel | à remplir | Une mi-temps qui fait monter le volume |
| Abstention excessive | L'agent s'abstient alors qu'il pouvait répondre | à remplir | 25 commentaires, seuil à 20 |

**Ce qu'une analyse d'erreurs doit contenir.** Pour chaque catégorie : un exemple réel, la cause probable, et ce que l'on peut corriger. « Le modèle s'est trompé » n'est pas une analyse.

---

## 7. Résultats

| Mesure | Valeur | Dataset | Version | Date | Commande |
| :-- | :-- | :-- | :-- | :-- | :-- |
| Macro-F1 baseline | à mesurer | — | — | — | — |
| Macro-F1 modèle retenu | à mesurer | — | — | — | — |
| Gain vs baseline | à mesurer | — | — | — | — |
| Macro-F1 football | à mesurer | — | — | — | — |
| Rappel des pics | à mesurer | — | — | — | — |
| Fausses alertes | à mesurer | — | — | — | — |
| Agent (sur 80) | à mesurer | — | — | — | — |
| Latence API | à mesurer | — | — | — | — |
| Fraîcheur par lot | à mesurer | — | — | — | — |

**Aucune ligne de ce tableau ne peut être remplie par une prévision.** Un tableau de résultats vide est un aveu de travail en cours ; un tableau rempli d'estimations est une faute.

---

## 8. Limites de l'évaluation

| Limite | Effet sur les conclusions |
| :-- | :-- |
| Le corpus football est petit | L'intervalle de confiance est large : la différence de deux points peut être du bruit |
| La licence de certaines sources n'est pas confirmée | Les résultats qui en proviennent sont annexes, pas principaux |
| Le corpus ne représente qu'une population connectée | Aucune conclusion sur « l'opinion des supporters » |
| L'ironie n'est pas résolue | Le score plafonne, et la limite doit être écrite |
| Le test par match est peu nombreux | La généralisation est suggérée, pas démontrée |
| L'agent est évalué sur dix questions | Ce n'est pas une évaluation statistique, c'est une recette |
| Les chronologies de match sont saisies à la main | La corrélation pics ↔ faits peut être décalée |
| Un seul annotateur peut avoir produit certains lots | L'accord n'est pas mesurable sur ces lots |

---

## 9. Critères d'acceptation du projet

| Niveau | Critère | Preuve |
| :-- | :-- | :-- |
| MVP L2 | Les 20 cas sont exécutés et le parcours est démontrable | Journal d'exécution daté |
| MVP L2 | Un score est mesuré, daté, avec dataset et version | Fichier de métriques |
| MVP L2 | Trois échecs sont analysés | Section d'analyse d'erreurs |
| Modèle | Au moins un modèle atteint le seuil minimal sur le test darija | Tableau de résultats |
| Modèle | La comparaison baseline / modèle est reproductible par une commande | Commande documentée |
| Pics | Le rappel et les fausses alertes sont mesurés sur au moins deux matchs | Tableau de pics |
| Agent | Le score de recette atteint 70/80 avec zéro sur les cas sensibles | Grille remplie |
| Global | Aucune métrique inventée ne figure dans un document | Revue croisée |

---

## 10. Ce que l'évaluation ne dira jamais

- Elle ne dira pas que Mioevents « comprend » la darija : elle dira qu'il classe correctement un échantillon.
- Elle ne dira pas que le modèle est « meilleur » sans intervalle de confiance.
- Elle ne dira pas que les pics détectés sont des mécontentements : elle dira que le volume a augmenté.
- Elle ne dira pas que l'agent a raison : elle dira qu'il cite ses sources ou s'abstient.
- Elle ne dira pas que le résultat vaut pour tous les matchs : elle dira qu'il vaut pour les matchs du test.

---

## 11. Décisions en attente d'approbation

| ID | Question | Qui valide |
| :-- | :-- | :-- |
| DEC-022 | La métrique principale est-elle le test darija officiel avant le test football ? | Encadrant |
| DEC-038 | Le seuil d'acceptation de l'agent à 70/80 est-il acceptable ? | Encadrant |
| DEC-039 | Le nombre de matchs du test football (deux au minimum) est-il suffisant ? | Encadrant |
| DEC-040 | Les dix questions de recette de l'agent sont-elles validées comme jeu figé ? | Encadrant |
| DEC-041 | La publication des faux positifs de détection de pics est-elle exigée ? | Encadrant |

**Question ouverte à porter au responsable :** si aucun modèle n'atteint le seuil minimal sur le test darija, le rapport doit-il publier le meilleur résultat obtenu avec sa limite, ou présenter la baseline comme seul résultat et le modèle avancé comme travail en cours ? La seconde option est plus honnête ; la première est plus conforme à l'attendu du module. C'est un arbitrage qui appartient à l'encadrant.
