# Documentation Mioevents — index

**Projet :** Mioevents — **Binôme :** Ihssane Moutchou, Aymen Ichqarrane
**Encadrant :** Larhlimi Abderrahim — **Établissement :** EMSI
**Dernière mise à jour :** 03/12/2026

Cette documentation est la référence du projet : une seule série de treize documents numérotés, à la racine de `docs/`. Les sept anciens documents sont regroupés dans `docs/historique/` avec leur texte conservé et leurs liens internes mis à jour ; ils racontent l'historique et ne sont ni réécrits, ni supprimés.

```
docs/
  README.md                        ce fichier : index et ordre de lecture
  00_PROJECT_VISION.md … 12_…      les treize documents de référence
  historique/                      sept anciens documents, texte conservé
```

---

## Les treize documents numérotés

| # | Document | Rôle | À lire si… |
| :-: | :-- | :-- | :-- |
| 00 | `00_PROJECT_VISION.md` | Vision, socle en neuf concepts, cartographie, décisions | Vous voulez comprendre le produit en une page |
| 01 | `01_REQUIREMENTS.md` | Exigences `REQ-F`, `REQ-NF`, `REQ-BD` et conflits | Vous cherchez une exigence précise |
| 02 | `02_MVP_L2.md` | MVP L2, 20 cas, seuils, définition de « terminé » | Vous voulez savoir ce qui est livré le 17/12 |
| 03 | `03_DATA_STRATEGY.md` | Sources, licences, quota, volumétrie, RGPD | Vous touchez aux données |
| 04 | `04_ARCHITECTURE.md` | Deux profils, C4, stack imposée, socle commun | Vous cherchez où tourne une brique |
| 05 | `05_DATA_MODEL.md` | Modèle conceptuel, dictionnaire, tables, médaillon | Vous créez une table ou un champ |
| 06 | `06_EVALUATION.md` | Métriques, seuils, jeu de test, analyse d'erreurs | Vous publiez un chiffre |
| 07 | `07_BIGDATA_PROPOSAL.md` | Fiche d'une page, Lambda, médaillon, livrables | Vous préparez le module Big Data |
| 08 | `08_ROADMAP.md` | J1 à J10, parallélisation, replis, RACI | Vous planifiez une journée |
| 09 | `09_RISKS_GOVERNANCE.md` | Risques, portes de qualité, journal des décisions | Vous cherchez une décision |
| 10 | `10_DEMO_RUNBOOK.md` | Démonstration en 13 étapes, 20 cas, hors ligne | Vous préparez la soutenance |
| 11 | `11_GUIDE_DEBUTANT.md` | Tout expliqué simplement, vocabulaire et parcours | Vous découvrez le projet |
| 12 | `12_VISION_DIVISION_CONFORMITE.md` | Division du travail, conformité, trois décisions tranchées | Vous voulez savoir qui fait quoi et ce qui est décidé |

---

## Ordre de lecture, si vous découvrez le projet

1. **11** — le vocabulaire, sans jargon.
2. **12** — la division du travail et la conformité aux consignes.
3. **00** — la vision et ce que « réussi » veut dire.
4. **02** — le MVP et ses 20 cas.
5. **10** — la démonstration.
6. Le reste, au besoin et par section.

---

## Trois règles de lecture

1. **Un chiffre sans date, dataset, version de modèle et commande n'est pas un résultat.** Sinon, c'est une intention.
2. **Ce qui n'est pas fait s'écrit « non fait ».** Aucune case vide ne se remplit avec une valeur inventée.
3. **Une décision sans statut écrit n'est pas une décision.** Une décision tranchée est appliquée et réversible ; une décision validée porte une date et un valideur.

---

## Où poser une question

| Sujet | Qui répond | Où c'est écrit |
| :-- | :-- | :-- |
| Périmètre, livrables, soutenance | Enseignant du module | `00_PROJECT_VISION.md` §11, `09_RISKS_GOVERNANCE.md` §8 |
| Architecture, planning, priorités | Encadrant | `08_ROADMAP.md` §9, `09_RISKS_GOVERNANCE.md` §5.5 |
| Données, annotation, seuils | Binôme, puis encadrant | `03_DATA_STRATEGY.md` §7, `06_EVALUATION.md` §11 |
| Chaîne Big Data, outils imposés | Enseignant du module Big Data | `07_BIGDATA_PROPOSAL.md` §14 |
| Accès, clés, quotas | Binôme | `03_DATA_STRATEGY.md` §3, `10_DEMO_RUNBOOK.md` §1 |

---

## Ce qui a changé le 03/12/2026

- **Trois décisions bloquantes ont été tranchées** par le binôme : version de Python (DEC-031), Lambda (DEC-010) et capture de changements (DEC-054) — détail et justification dans `12_VISION_DIVISION_CONFORMITE.md` §4.
- **Le format binôme et la division nominative en trois lots ont été confirmés par l'enseignant le 03/12/2026** (DEC-052) — `12_VISION_DIVISION_CONFORMITE.md` §3.
- **Une matrice de conformité** relie chaque consigne des deux modules et chaque brique de la stack imposée à son rôle et à son état réel — `12_VISION_DIVISION_CONFORMITE.md` §5.
- **Un nettoyage de cohérence** a été fait sur les documents 00 à 11 : noms, statuts de décision, seuils et formulations, sans aucune suppression.
- **Une seule documentation** : les treize documents de référence sont à la racine de `docs/`, les sept anciens dans `docs/historique/`, sans doublon de numérotation ni dossier séparé.

- **Une base exécutable** : paquet `mioevents`, `pyproject.toml` et premier test qui passe (J1).
- **Échéance corrigée** : le module Big Data est dû le **13/12/2026**, et non le 01/01/2027 ; l'ordre du calendrier est révisé dans `08_ROADMAP.md` §0.

Aucun fichier de code existant n'a été modifié ; la base exécutable a été ajoutée le 03/12/2026. Les documents antérieurs sont intacts.
