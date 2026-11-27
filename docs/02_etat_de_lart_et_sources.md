# État de l'art et sources de données — v1.0

**Projet :** Plateforme de Social Listening et d'analyse de sentiments pour les événements de football
**Étudiants :** Ihssane Moutchou, Aymen Ichqarrane — **Encadrant :** Larhlimi Abderrahim — **Établissement :** EMSI
**Date :** 27/11/2026 — **Jalon :** Semaine 2 — État de l'art et sources de données
**Critère de validation visé :** sources et contraintes documentées.

> Toute donnée citée est datée et marquée **V** (vérifiée sur la source primaire le 27/11/2026) ou **ÀV** (à vérifier au lancement de la collecte). Cette distinction est une exigence du sujet : un dataset cité mais non vérifié ne doit pas être utilisé comme si sa licence était acquise.

---

## 1. Méthode de revue

| Élément | Choix |
| :-- | :-- |
| Bases interrogées | ACL Anthology, arXiv, Springer, IEEE, Google Scholar, Hugging Face Datasets/Models, dépôts GitHub des campagnes |
| Période | 2017–2026 (priorité 2020–2026 pour les modèles) |
| Requêtes principales | `moroccan arabic sentiment`, `darija NLP`, `arabizi sentiment`, `multilingual sentiment benchmark`, `twitter sentiment african languages`, `burst detection social media`, `topic extraction short text`, `football social listening` |
| Critères d'inclusion | (i) tâche de classification de sentiment, (ii) langue arabe/dialectale ou multilingue, (iii) données ou modèle accessible, (iv) résultats quantifiés |
| Critères d'exclusion | articles sans données ni évaluation, langues hors périmètre, travaux non reproductibles |
| Volume retenu | 24 références, dont 9 datasets/modèles directement mobilisables |

---

## 2. État de l'art

### 2.1 De la classification de sentiment aux modèles pré-entraînés

Trois générations se succèdent, et le projet doit **explicitement** se situer par rapport aux trois.

| Génération | Principe | Forces | Limites sur notre sujet |
| :-- | :-- | :-- | :-- |
| Lexiques et règles | Dictionnaires de polarité + négation + intensifieurs | Transparent, aucun entraînement, très rapide | Ne couvre ni la darija ni l'arabizi ; aucune robustesse au code-switching ; F1 plafonne bas |
| ML classique (TF-IDF + LR/SVM) | Représentation sac-de-mots, frontière linéaire | Solide, rapide, explicable, peu de données suffisent | Ignore l'ordre des mots, l'ironie, les formes non vues ; très sensible à l'orthographe darija non standardisée |
| Transformers pré-entraînés | Auto-attention, pré-entraînement massif puis *fine-tuning* | Contexte, transfert inter-langues, état de l'art | Coût de calcul, dépendance à un modèle adapté au dialecte, risque de surapprentissage sur petit corpus |
| LLM génératifs (zéro/few-shot) | Prompting, éventuellement sortie structurée | Aucune annotation requise, bonne compréhension | Coût par appel, non déterminisme, hallucination d'étiquettes, difficile à évaluer reproductiblement en PFA |

**Conséquence pour le projet.** La baseline **TF-IDF + régression logistique / SVM** n'est pas un pis-aller : c'est le point de comparaison exigé par le sujet, et elle est indispensable pour démontrer l'apport réel des transformers. Le LLM génératif est exclu du chemin critique (coût et reproductibilité) et reste une extension possible.

### 2.2 Le cas de l'arabe dialectal et de la darija

Quatre difficultés structurent la littérature.

1. **Diglossie et absence d'orthographe standard.** Un même mot darija s'écrit de plusieurs façons ; le prétraitement ne peut pas s'appuyer sur un dictionnaire fermé. Conserver le texte brut à côté du texte normalisé est une exigence de traçabilité, pas un luxe.
2. **Arabizi.** L'écriture en caractères latins avec chiffres (`3`, `7`, `9`, `5`) est massive dans les commentaires de football. Les conventions varient d'un scripteur à l'autre ; une translittération automatique agressive détruit de l'information. La littérature récente traite l'arabizi comme une **modalité à part entière** (DarijaBERT-arabizi, DarijaBERT-mix) plutôt que comme du bruit.
3. **Code-switching.** `l'arbitre m3ndoch niveau`, `had player is amazing` : le message mélange trois systèmes. Un classifieur monolingue échoue ; il faut soit un modèle multilingue, soit une normalisation commune, soit les deux.
4. **Domaine.** « L'arbitre nous a volés » n'est interprétable qu'avec un contexte footballistique. Aucun corpus généraliste ne couvre cette polarité-là, ce qui justifie un corpus spécialisé (cf. §4).

### 2.3 Modèles pré-entraînés candidats

| Modèle | Éditeur | Vocab | Paramètres | Données de pré-entraînement | Intérêt pour le projet | Réf. |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| **MARBERTv2** | UBC-NLP | 100 K (WordPiece) | ~163 M | ~15,6 Md tokens de tweets arabes, dialectes + MSA | Meilleure couverture dialectale large ; régulièrement en tête sur les benchmarks arabes récents | [3] |
| **DarijaBERT / -arabizi / -mix** | SI2M Lab (INSEA) & AIOX Labs | 80 K | ~147 M | ~691 Mo de darija (histoires web, commentaires YouTube de 40 chaînes, tweets) + variantes arabizi | Seul modèle **mono-dialecte marocain**, avec une variante arabizi : adéquation maximale au script réel des supporters | [4] |
| **XLM-R-base** | Meta AI | 250 K | ~270 M | 2,5 To, 100 langues | Couvre nativement FR/EN/AR : indispensable pour les commentaires mixtes et l'évaluation multilingue | [5] |
| **AraBERTv0.2-Twitter** | AUB | 64 K | ~136 M | 60 M tweets arabes | Bon compromis MSA + dialectes, pré-entraîné sur Twitter | [6] |
| **mDeBERTaV3-base** | Microsoft | 250 K | ~278 M | Multilingue, pré-entraînement type ELECTRA | A surpassé DarijaBERT sur le sous-corpus darija d'AfriSenti dans une soumission SemEval | [10], [2] |
| **CamemBERT** | Inria | 32 K | ~110 M | OSCAR français | Pertinent uniquement pour la composante française | [11] |

**Nuance importante issue de la littérature.** Un modèle spécialisé dans le dialecte n'est pas automatiquement le meilleur : lors de SemEval-2023 Task 12, sur la piste darija, **mDeBERTaV3 a devancé DarijaBERT** (environ 0,51 de F1 moyen pour ce dernier), et les meilleurs systèmes de la campagne atteignent ~71 de F1 pondéré toutes langues confondues [2], [12]. Sur des benchmarks arabes plus récents, MARBERTv2 obtient des Macro-F1 de l'ordre de 79–83 selon les corpus [13], [14]. **Conclusion : il faut mesurer, pas supposer.** Le protocole du cahier des charges compare donc trois familles (DarijaBERT-mix, MARBERTv2, XLM-R) sur les mêmes splits, avec la baseline comme plancher.

### 2.4 Extraction de sujets et de mots-clés

| Approche | Usage retenu | Réf. |
| :-- | :-- | :-- |
| TF-IDF uni/bi-grammes | Première extraction, explicable, sans entraînement | — |
| Dictionnaire football (arbitrage, VAR, penalty, gardien, défense, attaque, carton, ambiance) | Ancrage métier, résistant aux petits volumes | — |
| KeyBERT | Expressions candidates par similarité d'embeddings | [15] |
| BERTopic | Regroupement non supervisé, extension | [16] |
| LDA | Comparaison académique classique | [17] |

Le dictionnaire métier est prioritaire : sur 1 200 commentaires, un modèle non supervisé produit des thèmes instables, alors qu'un lexique football + TF-IDF donne un résultat défendable et vérifiable en soutenance.

### 2.5 Détection des moments marquants

Deux familles sont mobilisables :

1. **Détection de ruptures sur série temporelle** : score z robuste (médiane + MAD) sur fenêtres glissantes, CUSUM, EWMA. Simple, explicable, paramétrable — retenu pour le MVP.
2. **Détection de *bursts* par modèle de flux** : Kleinberg (2003), modèle à deux états (normal / burst) par automate à coût [18]. Plus rigoureux académiquement, plus coûteux à calibrer — retenu comme comparaison si le temps le permet.

**Piège à documenter explicitement :** un pic de volume signifie « on parle plus », **pas** « on est mécontent ». Le dashboard doit donc afficher séparément *volume* et *polarité*, et une alerte doit porter les deux dimensions. C'est un point de méthode qui sera demandé en soutenance.

### 2.6 Outils commerciaux et lacune identifiée

Les plateformes de Social Listening (Brandwatch, Talkwalker, Sprout Social, Meltwater) couvrent le volume, les tendances et la gestion de crise, avec des connecteurs nombreux et des SLA industriels. Leurs limites, du point de vue de ce projet :

- couverture faible ou non documentée de la **darija en arabizi** ;
- pas de segmentation fine par **événement de match** (but, VAR, carton) sans configuration lourde ;
- coût incompatible avec un club de Botola ou un média indépendant ;
- boîte noire : impossible d'auditer le modèle ni de reproduire une mesure.

**Positionnement du projet :** un outil académique, ouvert, reproductible et spécialisé football/darija, qui ne prétend pas remplacer ces plateformes mais démontre qu'une analyse fiable est possible avec des ressources gratuites.

### 2.7 Synthèse des verrous

| Verrou | Conséquence sur la conception |
| :-- | :-- |
| Absence de corpus football darija public | Nécessité d'annoter un corpus propre (1 200–1 500 messages) |
| Orthographe non standardisée | Double représentation brut / normalisé, normalisation arabizi versionnée |
| Classes déséquilibrées (le neutre domine souvent) | Macro-F1 comme métrique principale, split stratifié, pas d'accuracy seule |
| Fuite de données entre train et test | Split **par événement** (matchs entiers tenus à l'écart) |
| Accès aux plateformes restreint | Import CSV comme source de première classe |
| Petits volumes → variance élevée | IC bootstrap, 3 graines, comparaison appariée |

---

## 3. Inventaire des sources de données

### 3.1 Corpus annotés candidats

| # | Source | Langue / script | Taille | Classes | Licence | Accès | Statut | Décision |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| D1 | **AfriSenti — SemEval-2023 Task 12, piste `ary`** (darija marocaine) | Darija, arabe **et** latin (arabizi) | 5 584 train / 1 216 dev / 2 962 test | 3 (pos/neg/neutre) | **CC-BY-4.0** | GitHub `afrisenti-semeval/afrisent-semeval-2023`, miroirs Hugging Face | **V** | **RETENU — corpus d'entraînement principal** |
| D2 | **MSAC** (Moroccan Sentiment Analysis Corpus) | Darija, arabe | 2 000 tweets | **2** (pos/neg) | Usage recherche, **à confirmer** | Dépôt académique | **ÀV** | **RETENU — secondaire** (apport de masse positive/négative, pas de neutre) |
| D3 | **DarijaReviews** | Darija, mixte | 851 avis (456 pos / 273 neg / 122 neutre), 11 thèmes | 3 | À confirmer | Hugging Face / article [13] | **V** (composition), **ÀV** (licence) | **RETENU — test de robustesse arabizi** (domaine non sportif : hors entraînement principal) |
| D4 | **UMSAB** via `cardiffnlp/tweet_sentiment_multilingual` | AR, FR, EN, DE, HI, IT, PT, ES | ~3 030 par langue (24,3 k au total) | 3 | À confirmer (miroir HF) | Hugging Face | **V** (taille, classes) | **RETENU — évaluation multilingue comparée** |
| D5 | **TweetEval — sentiment** (SemEval-2017 Task 4 A) | Anglais | 45 k / 5 k / 50 k | 3 | « sans restriction » pour TweetEval, mais tâches dérivées et Twitter imposent leurs conditions ; miroir HF : *unknown* | GitHub CardiffNLP (identifiants de tweets) | **V** | **Secondaire** (anglais seulement ; texte non redistribuable) |
| D6 | **SemEval-2017 Task 4 A — arabe** | Arabe (MSA + dialectes) | ~10 k | 3 | Conditions de la campagne, identifiants de tweets | Site SemEval | **V** | **Secondaire** (recouvrement partiel avec D1) |
| D7 | **MTCD** (Moroccan Topic Classification Dataset) | Darija | Corpus de classification thématique | Thèmes | Voir article [4] | Hugging Face | **ÀV** | **Secondaire — utile au module B (sujets)** |
| D8 | **Allociné** (avis de films) | Français | 200 k (160/20/20) | **2** | Recherche | Hugging Face `allocine` | **V** | **Rejeté** pour la tâche 3 classes ; possible appoint binaire |
| D9 | **Corpus football maison** | Darija (arabe + arabizi), FR, EN, mixte | **1 200–1 500** cible | 3 | Produit par l'équipe → CC-BY-4.0 pour le corpus annoté, **textes non redistribués** (identifiants + empreintes) | Annotation interne (Label Studio / Doccano) | À produire | **RETENU — adaptation au domaine et test final** |
| D10 | **Données synthétiques** | Toutes | Variable | 3 | Produit par l'équipe | Générateur scripté, marqué `synthetic=true` | À produire | **RETENU — démonstration et tests uniquement, jamais dans les métriques finales** |
| D11 | **Chronologies de match** (buts, cartons, VAR) | Structuré | ~15–25 événements / match | — | Saisie manuelle ou API sportive | Saisie CSV | À produire | **RETENU — corrélation pics ↔ faits de match** |

### 3.2 Sources de collecte (plateformes)

| Plateforme | Ce qui est accessible | Contrainte mesurée | Coût | Décision |
| :-- | :-- | :-- | :-- | :-- |
| **YouTube Data API v3** | Commentaires de vidéos publiques (`commentThreads.list`), réponses, live chat (`liveChatMessages.list`) | Quota par défaut : **10 000 unités/jour** pour les endpoints courants ; `commentThreads.list` et `comments.list` = **1 unité** ; `search.list` = **bucket séparé de 100 appels/jour** ; `liveChatMessages.list` = **5 unités** ; réinitialisation à minuit PT. Extension de quota soumise à audit de conformité. **V** [19] | Gratuit dans le quota | **RETENU — source principale** |
| **X (Twitter) API** | Recherche récente (7 derniers jours), recherche archivale selon offre | Accès payant, tarification par usage/crédits, quotas stricts ; pas d'offre gratuite exploitable pour un volume de match. Conditions de rediffusion restrictives. **ÀV** (tarifs au lancement) [20] | Élevé | **Secondaire / optionnel** — jamais dans le chemin critique |
| **Instagram (Graph API)** | Contenus publics avec compte professionnel et permissions validées | Revue d'application, permissions spécifiques, pas de recherche libre par hashtag pour un compte étudiant | Gratuit mais bloquant | **Hors périmètre production** — import manuel possible |
| **TikTok (Research API)** | Recherche de contenus publics | Réservée à des chercheurs éligibles (institution, région, projet approuvé) | Gratuit mais non garanti | **Hors périmètre** [21] |
| **Import CSV** | N'importe quel export autorisé | Aucune contrainte technique | 0 | **RETENU — source de première classe, mode hors-ligne et démonstration** |

**Conséquence de conception.** La collecte doit être **abstraite derrière une interface de connecteur** : `CsvConnector`, `YouTubeConnector`, `ReplayConnector` (rejoue un fichier avec des horodatages simulés). Le pipeline ne doit jamais dépendre d'une API pour fonctionner, sinon la démonstration devient fragile le jour de la soutenance.

### 3.3 Contraintes juridiques et éthiques

| Sujet | Règle appliquée |
| :-- | :-- |
| Conditions d'utilisation | Uniquement les API officielles, aucun scraping hors CGU ; conservation des CGU par source dans la documentation |
| Redistribution | **Aucun texte brut versionné.** Le dépôt ne contient que des identifiants, des empreintes SHA-256 et des statistiques agrégées (`.gitignore` déjà en place) |
| Données personnelles | Pas de nom d'utilisateur en clair : `author_hash` (SHA-256 salé) ; pas de profilage individuel ; pas de contenu privé |
| Cadre légal | Loi 09-08 (Maroc) sur la protection des données personnelles ; principe de minimisation et de durée de conservation |
| Rétention | 90 jours pour les commentaires bruts, agrégats conservés sans limite ; script de purge fourni |
| Décès de contenu | Un commentaire supprimé à la source peut être purgé lors d'une resynchronisation ; les agrégats historiques restent valides |
| Biais | Le corpus reflète les opinions d'une population connectée : mention explicite en limitations du rapport |

---

## 4. Décision de dataset — ADR-001

### 4.1 Contexte de la décision

Le projet a besoin de **deux choses différentes**, souvent confondues :

1. un **corpus annoté** pour apprendre à reconnaître un sentiment (données génériques, déjà étiquetées) ;
2. des **données de football** pour que le modèle comprenne le vocabulaire et les enjeux d'un match (données de domaine, non étiquetées à la source).

Aucun corpus public ne fournit les deux : il n'existe pas, à notre connaissance, de dataset public de sentiment en darija spécialisé football. La décision porte donc sur une **combinaison**, pas sur un fichier unique.

### 4.2 Options évaluées

| Option | Description |
| :-- | :-- |
| **A** | AfriSenti `ary` seul |
| **B** | AfriSenti + MSAC + DarijaReviews (empilement de corpus publics) |
| **C** | AfriSenti `ary` **+ corpus football annoté maison** |
| **D** | Corpus football maison seul |
| **E** | Corpus synthétique généré par LLM |

### 4.3 Matrice de décision (notes de 1 à 5, 5 = meilleur)

| Critère | Poids | A | B | C | D | E |
| :-- | --: | --: | --: | --: | --: | --: |
| Adéquation au domaine football | 25 % | 1 | 2 | **5** | 5 | 4 |
| Couverture darija / arabizi / code-switching | 25 % | 5 | 5 | **5** | 4 | 3 |
| Qualité et traçabilité de l'annotation | 15 % | 4 | 3 | **4** | 4 | 2 |
| Taille du corpus | 10 % | 4 | 4 | 2 | 1 | 5 |
| Licence et conformité | 15 % | 5 | 3 | **5** | 5 | 3 |
| Reproductibilité de l'accès | 10 % | 5 | 4 | **5** | 5 | 3 |
| **Score pondéré** | 100 % | **3,75** | **3,45** | **4,55** | **4,20** | **3,30** |

*Détail du calcul pour l'option retenue C :* 0,25×5 + 0,25×5 + 0,15×4 + 0,10×2 + 0,15×5 + 0,10×5 = 1,25 + 1,25 + 0,60 + 0,20 + 0,75 + 0,50 = **4,55**.

### 4.4 Décision

> **Option C retenue.** Le corpus d'entraînement principal est **AfriSenti `ary`** (licence CC-BY-4.0, splits officiels, 3 classes, script arabe **et** latin). Un **corpus football de 1 200 à 1 500 commentaires annotés par l'équipe** est construit en parallèle : il sert à la fois d'**ensemble d'adaptation au domaine** (S6) et d'**ensemble de test final par match** (S9). UMSAB complète l'évaluation multilingue (FR/EN/AR) ; MSAC et DarijaReviews servent de tests de robustesse secondaires.

### 4.5 Justification

1. **Pertinence du domaine.** Aucun corpus public ne couvre le football : sans corpus maison, l'objectif O2 mesurerait la performance sur des tweets génériques, pas sur le produit. Le corpus maison est donc **indispensable**, pas optionnel — mais il ne peut pas être la seule source, faute de volume.
2. **Volume suffisant pour apprendre.** 5 584 exemples d'entraînement darija, annotés par plusieurs annotateurs, avec un test officiel de 2 962 exemples : c'est le seul corpus public de cette taille pour la darija en 3 classes. C'est ce qui rend la comparaison baseline/transformer **statistiquement défendable**.
3. **Licence exploitable.** CC-BY-4.0 permet l'usage académique, la modification et la citation, avec attribution. Cela sécurise le livrable « code Git » et la publication du rapport.
4. **Double script.** AfriSenti `ary` contient de l'arabe **et** de l'arabizi : le modèle apprend les deux graphies, ce qui est exactement la réalité des commentaires de supporters.
5. **Test tenu à l'écart crédible.** Les splits officiels train/dev/test évitent de « bricoler » un découpage maison et rendent les résultats comparables à la littérature (SemEval-2023 Task 12).
6. **Séparation nette des rôles.** Entraîner sur AfriSenti puis tester sur des matchs tenus à l'écart mesure la **généralisation à un nouvel événement**, qui est la vraie question industrielle — et non une performance gonflée par la proximité des exemples.

### 4.6 Ce qui invaliderait cette décision

| Signal d'alerte | Réaction prévue |
| :-- | :-- |
| Macro-F1 < 0,50 sur `ary` avec tous les modèles | Revenir à un modèle multilingue plus simple, revoir la normalisation, vérifier l'alignement des étiquettes |
| Corpus football < 800 annotations à la fin S5 | Basculer sur un test de robustesse qualitatif (50 exemples commentés) et assumer la limite dans le rapport |
| κ de Cohen < 0,60 | Réviser le guide d'annotation, arbitrage par un 3ᵉ annotateur, fusion des cas ambigus en `neutral` documenté |
| Licence de MSAC/DarijaReviews non confirmée | Les retirer des métriques principales ; usage exploratoire seulement |
| Quota YouTube insuffisant pendant un match | Mode `ReplayConnector` sur un CSV capturé, démonstration explicitement étiquetée |

### 4.7 Conséquences

- Un **temps d'annotation** doit être budgété dès la S4 (~3 semaines, 2 annotateurs).
- Le dépôt doit contenir un **guide d'annotation** et un **manifeste de dataset** (source, licence, empreinte, date, nombre de lignes) — la donnée elle-même reste hors Git.
- Les rapports de métriques doivent toujours préciser **sur quel corpus** la mesure a été faite (`ary_test`, `football_test`, `umsab_fr`…), sinon les chiffres ne veulent rien dire.

---

## 5. Protocole de données

### 5.1 Schéma du corpus (identique pour toutes les sources)

| Colonne | Type | Description |
| :-- | :-- | :-- |
| `id` | string | Identifiant interne stable (`source:external_id`) |
| `source` | enum | `afrisenti`, `msac`, `darijareviews`, `umsab`, `youtube`, `csv`, `synthetic` |
| `text_raw` | string | Texte d'origine, **jamais modifié** |
| `text_normalized` | string | Sortie du pipeline de normalisation (recalculable) |
| `lang` | enum | `ar`, `fr`, `en`, `mixed` |
| `script` | enum | `arabic`, `latin`, `mixed` |
| `sentiment` | enum | `positive`, `negative`, `neutral` |
| `annotator_agreement` | float | Accord inter-annotateurs pour le corpus maison (sinon vide) |
| `event_id` | string | Match associé (corpus football uniquement) — **clé de split** |
| `published_at` | datetime | Horodatage de publication (UTC) |
| `split` | enum | `train`, `dev`, `test` |
| `license` | string | Licence de la source |
| `synthetic` | boolean | Vrai pour les données générées |

### 5.2 Règles de découpage

1. **Stratification** par classe pour tous les corpus.
2. **Groupement par événement** pour le corpus football : tous les commentaires d'un match sont dans le même split. Aucun match ne peut apparaître dans deux splits.
3. **Déduplication** par empreinte SHA-256 du texte normalisé avant découpage (les doublons entre splits sont la première cause de F1 artificiellement haut).
4. **Vérification automatique** : un test échoue si l'intersection des `content_hash` entre train et test est non vide.
5. **Graines fixées** (`random_state=42`) et splits sauvegardés en CSV versionné par empreinte.

### 5.3 Protocole d'annotation du corpus football

| Étape | Règle |
| :-- | :-- |
| Échantillonnage | Par match, par source et par langue, pour éviter la sur-représentation d'un fil |
| Guide | 1 page : définitions des 3 classes, 12 exemples frontières, règle pour l'ironie, pour la négation (`ماشي زوين`), pour les messages informatifs (`المباراة 20h` → neutre) |
| Pré-annotation | Modèle baseline pour pré-remplir, toujours revu par un humain (jamais accepté tel quel) |
| Annotateurs | 2 annotateurs indépendants sur 100 % du corpus |
| Accord | κ de Cohen calculé par lot de 200 ; cible ≥ 0,60 ; sinon révision du guide |
| Arbitrage | Désaccords résolus par discussion ; si irréductible, 3ᵉ annotateur, sinon exclusion documentée |
| Outil | Label Studio (ou Doccano), configuration de taxonomie versionnée dans `configs/` |
| Versionnage | `dataset_card.md` par version : date, nombre de lignes, κ, répartition des classes, empreinte |

### 5.4 Volumétrie cible

| Corpus | Train | Dev | Test | Total |
| :-- | --: | --: | --: | --: |
| AfriSenti `ary` | 5 584 | 1 216 | 2 962 | 9 762 |
| Football maison | ~800 | ~200 | ~300 (≥ 2 matchs tenus à l'écart) | ~1 300 |
| UMSAB (par langue) | ~2 100 | ~370 | ~560 | ~3 030 |

---

## 6. Bibliographie

| # | Référence |
| :-- | :-- |
| [1] | Muhammad, S. H. et al. (2023). *AfriSenti: A Twitter Sentiment Analysis Benchmark for African Languages.* EMNLP 2023. https://aclanthology.org/2023.emnlp-main.862/ |
| [2] | Muhammad, S. H. et al. (2023). *SemEval-2023 Task 12: Sentiment Analysis for African Languages (AfriSenti-SemEval).* SemEval 2023. https://aclanthology.org/2023.semeval-1.315/ |
| [3] | Abdul-Mageed, M., Elmadany, A., Nagoudi, E. M. B. (2021). *ARBERT & MARBERT: Deep Bidirectional Transformers for Arabic.* ACL 2021. https://aclanthology.org/2021.acl-long.551/ — modèle : https://huggingface.co/UBC-NLP/MARBERTv2 |
| [4] | Gaanoun, A. et al. (2024). *DarijaBERT: a step forward in NLP for the written Moroccan dialect.* International Journal of Data Science and Analytics. https://doi.org/10.1007/s41060-023-00498-2 — modèles : https://huggingface.co/SI2M-Lab/DarijaBERT |
| [5] | Conneau, A. et al. (2020). *Unsupervised Cross-lingual Representation Learning at Scale.* ACL 2020. https://aclanthology.org/2020.acl-main.747/ |
| [6] | Antoun, W., Baly, F., Hajj, H. (2020). *AraBERT: Transformer-based Model for Arabic Language Understanding.* OSACT 2020. https://aclanthology.org/2020.osact-1.2/ |
| [7] | Devlin, J. et al. (2019). *BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding.* NAACL 2019. https://aclanthology.org/N19-1423/ |
| [8] | Vaswani, A. et al. (2017). *Attention Is All You Need.* NeurIPS 2017. https://arxiv.org/abs/1706.03762 |
| [9] | Barbieri, F. et al. (2020). *TweetEval: Unified Benchmark and Comparative Evaluation for Tweet Classification.* Findings of EMNLP 2020. https://aclanthology.org/2020.findings-emnlp.148/ |
| [10] | He, P. et al. (2021). *DeBERTaV3: Improving DeBERTa using ELECTRA-Style Pre-Training with Gradient-Disentangled Embedding Sharing.* arXiv:2111.09543. |
| [11] | Martin, L. et al. (2020). *CamemBERT: a Tasty French Language Model.* TACL 2020. https://aclanthology.org/2020.tacl-1.30/ |
| [12] | NLP-LISAC (2023). *NLP-LISAC at SemEval-2023 Task 12: Sentiment Analysis for Tweets expressed in African languages via Transformer-based Models.* https://aclanthology.org/2023.semeval-1.28/ — comparaison DarijaBERT / mDeBERTaV3 sur `ary` |
| [13] | *Evaluation of Arabic Large Language Models on Moroccan Dialect* (2025). Engineering, Technology & Applied Science Research, 15(2). https://etasr.com/index.php/ETASR/article/download/10331/4898 — évaluation de 14 modèles, composition de DarijaReviews |
| [14] | *Gradient Descenders at DialectSentEval 2026: A Comparative Study of Pretrained Arabic Transformers for Multi-Dialect Sentiment Analysis* (2026). ArabicNLP 2026. https://aclanthology.org/2026.arabicnlp-sharedtasks.178.pdf |
| [15] | Grootendorst, M. (2020). *KeyBERT: Minimal keyword extraction with BERT.* https://github.com/MaartenGr/KeyBERT |
| [16] | Grootendorst, M. (2022). *BERTopic: Neural topic modeling with a class-based TF-IDF procedure.* arXiv:2203.05794. |
| [17] | Blei, D. M., Ng, A. Y., Jordan, M. I. (2003). *Latent Dirichlet Allocation.* JMLR 3:993–1022. |
| [18] | Kleinberg, J. (2003). *Burst and Hierarchical Structure in Streams.* KDD 2003. https://doi.org/10.1145/956750.956778 |
| [19] | Google (2026). *YouTube Data API v3 — Quota Calculator.* https://developers.google.com/youtube/data/determine_quota_cost (consulté le 27/11/2026) |
| [20] | X Corp. *X API — Documentation développeur.* https://docs.x.com/ — tarification par usage, à revérifier au lancement |
| [21] | TikTok for Developers. *Research API.* https://developers.tiktok.com/products/research-api/ |
| [22] | Meta. *Instagram Platform — Graph API.* https://developers.facebook.com/docs/instagram-platform |
| [23] | Cohen, J. (1960). *A Coefficient of Agreement for Nominal Scales.* Educational and Psychological Measurement, 20(1), 37–46. |
| [24] | Wirth, R., Hipp, J. (2000). *CRISP-DM: Towards a Standard Process Model for Data Mining.* Proc. 4th Int. Conf. on Practical Application of Knowledge Discovery and Data Mining. |

### Sources à vérifier avant la collecte (obligation du sujet)

| Source | Point à vérifier | Échéance |
| :-- | :-- | :-- |
| MSAC | Licence exacte et conditions de redistribution | Avant S4 |
| DarijaReviews | Licence ; usage hors domaine autorisé | Avant S4 |
| Miroirs Hugging Face (UMSAB, AfriSenti) | Alignement avec la source primaire (nombre de lignes, étiquettes) | Avant S5 |
| X API | Tarification et quotas en vigueur | Avant toute tentative de collecte |
| MTCD | Licence et format | Avant S6 |
| Chronologies de match | Source et droits d'usage | Avant S6 |

---

## 7. Conclusion

L'état de l'art montre que la tâche est **techniquement résolue pour l'arabe dialectal** (transformers dialectaux ou multilingues, F1 comparables à ceux des langues riches), mais **non résolue pour la darija du football** : aucun corpus public, aucune référence sectorielle, une évaluation qui n'existe pas encore. C'est précisément l'espace du projet.

La décision de dataset (ADR-001) transforme cette lacune en plan de travail : **AfriSenti fournit la masse et la rigueur d'évaluation, le corpus football fournit la validité écologique**. Les deux sont nécessaires ; aucun ne suffit.

Le prochain jalon (S3) traduit cette décision en architecture : connecteurs abstraits, base relationnelle, pipeline en étapes traçables, dashboard. Le jalon suivant (S4) doit livrer le premier import réel et la première prédiction affichée.
