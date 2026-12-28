# 🗂️ STRUCTURE — TRPP13

![Version](https://img.shields.io/badge/version-v1.0.0--dev-003399?style=for-the-badge)
![Type](https://img.shields.io/badge/structure-réelle-003399?style=for-the-badge)

---

![Mise à jour](https://img.shields.io/badge/mise%20à%20jour-2026--12--28-orange?style=for-the-badge)

> Structure **réelle** du dépôt au 28/12/2026, suivie des écarts avec la structure cible. ✅ présent · 🟡 à créer · ⚠️ à corriger.

## 🧭 Sommaire

- [🌳 Arborescence réelle](#-arborescence-réelle)
- [📋 Détail des fichiers](#-détail-des-fichiers)
- [⚠️ Écarts et corrections](#️-écarts-et-corrections)
- [🎯 Structure cible v1.0](#-structure-cible-v10)
- [✅ Suivi](#-suivi)

## 🌳 Arborescence réelle

```text
TRPP13/
├── 📁 .github/
│   ├── 📁 ISSUE_TEMPLATE/
│   │   ├── .gitkeep
│   │   ├── bug_report.yml
│   │   ├── config.yml
│   │   ├── documentation.yml
│   │   ├── feature_request.yml
│   │   └── question.yml
│   ├── CODEOWNERS
│   ├── CODE_OF_CONDUCT.md
│   ├── CONTRIBUTING.md
│   ├── CONTRIBUTORS.md
│   ├── PULL_REQUEST_TEMPLATE.md
│   ├── SECURITY.md
│   └── SUPPORT.md
├── 📁 docs/
│   ├── README.md 
│   ├── 📁 License/
│   │   ├── CLAUSE.md
│   │   └── THIRD_PARTY_NOTICES.md
│   └── STRUCTURE.md
├── 📁 governance/
│   └── 📁 v1.0/
│       ├── README.md
│       ├── create_v1.0.sh
│       ├── issue_v1.0.md
│       ├── milestone_v1.0.md
│       └── release_v1.0.0.md
├── 📜 CHANGELOG.md
├── ⚖️ LICENSE
├── 📄 README.md
└── 🗺️ ROADMAP.md
```

## 📋 Détail des fichiers

### 🏠 Racine

| Fichier | Rôle | État |
|---|---|---|
| `README.md` | Présentation principale | ✅ |
| `ROADMAP.md` | Feuille de route v1.0 → v2.0 | ✅ |
| `CHANGELOG.md` | Historique des versions | ✅ |
| `LICENSE` | Licence privée ARMÉE | ✅ |

### 🐙 `.github/`

| Fichier | Rôle | État |
|---|---|---|
| `ISSUE_TEMPLATE/*.yml` (5) | Formulaires bug, fonctionnalité, question, documentation, configuration | ✅ |
| `ISSUE_TEMPLATE/.gitkeep` | Placeholder devenu inutile | ⚠️ à supprimer |
| `PULL_REQUEST_TEMPLATE.md` | Modèle de pull request | ✅ |
| `CODEOWNERS` | Propriétaires de code | ✅ |
| `CODE_OF_CONDUCT.md` | Code de conduite | ✅ |
| `CONTRIBUTING.md` | Guide de contribution | ✅ |
| `CONTRIBUTORS.md` | Liste des contributeurs | ✅ |
| `SECURITY.md` | Politique de sécurité | ✅ |
| `SUPPORT.md` | Support | ✅ |

GitHub détecte `CODE_OF_CONDUCT`, `CONTRIBUTING`, `SECURITY`, `SUPPORT` et le modèle de PR dans `.github/`. `CONTRIBUTORS.md` n'a pas de rôle spécial.

### 📚 `docs/`

| Fichier | Rôle | État |
|---|---|---|
| `License/CLAUSE.md` | Accord de contribution (CLA) | ⚠️ nom à corriger |
| `License/THIRD_PARTY_NOTICES.md` | Composants tiers | ✅ (emplacement à revoir) |
| `STRUCTURE.md` | Ce fichier | ✅ |

### 🏛️ `governance/v1.0/`

| Fichier | Rôle | État |
|---|---|---|
| `README.md` | Mode d'emploi du lot v1.0 | ✅ |
| `milestone_v1.0.md` | Milestone « v1.0 — Fondations » | ✅ |
| `issue_v1.0.md` | Issue de suivi v1.0 | ✅ |
| `release_v1.0.0.md` | Notes de la release v1.0.0 | ✅ |
| `create_v1.0.sh` | Script de lancement (gh CLI) | ✅ |

## ⚠️ Écarts et corrections

| # | Constat | Correction recommandée |
|---|---|---|
| 1 | `CLAUSE.md` : le fichier attendu s'appelle `CLA.md` | Renommer en `CLA.md` |
| 2 | `LICENSE` renvoie au CLA et à `THIRD_PARTY_NOTICES.md` comme fichiers racine | Les placer à la racine, ou mettre à jour les liens |
| 3 | Les fichiers de `.github/` utilisent des liens relatifs à la racine (`LICENSE`, `README.md`, `CLA.md`…) | Ajouter `../` aux liens (`../LICENSE`) ou ramener les fichiers à la racine |
| 4 | `.gitkeep` dans `ISSUE_TEMPLATE/` | Supprimer, le dossier n'est plus vide |
| 5 | `License/` : dossier au singulier et en majuscule initiale, doublon avec `LICENSE` | Utiliser `LICENSES/` à la racine pour les textes de licences tierces |
| 6 | `STRUCTURE.md` dans `docs/` | Le placer à la racine, ou mettre à jour les liens du README |
| 7 | Le script `create_v1.0.sh` référence `issue_v1.0.md` et `release_v1.0.0.md` par leur nom | Lancer depuis `governance/v1.0/`, ou adapter les chemins |
| 8 | Fichiers du lot v1.0 de code, de tests et de documentation absents | Voir la structure cible ci-dessous |

## 🎯 Structure cible v1.0

Ce qu'il reste à ajouter au dépôt réel :

```text
TRPP13/
├── 🐍 pyproject.toml            🟡
├── 🐍 requirements.txt          🟡
├── 🧪 Makefile                  🟡
├── 🙈 .gitignore                🟡
├── 🧹 .editorconfig             🟡
├── 📁 .github/workflows/ci.yml  🟡
├── 📁 config/example.json       🟡
├── 📁 docs/
│   ├── specs/SPEC-001-fondations.md                 🟡
│   ├── architecture/ADR-0001-socle-python-stdlib.md 🟡
│   ├── threat-model/THREAT_MODEL.md                 🟡
│   ├── guides/getting-started.md                    🟡
│   └── security/SECURITY_REVIEW_v1.0.md             🟡
├── 📁 src/trpp13/
│   ├── __init__.py · cli.py                         🟡
│   └── common/__init__.py · config.py · log.py      🟡
├── 📁 tests/unit/test_config.py · test_log_cli.py   🟡
└── 📁 LICENSES/                                     🟡
```

## 🔗 Vue d'ensemble

```mermaid
flowchart TD
  R[🏠 Racine] --> G[🐙 .github]
  R --> D[📚 docs]
  R --> GV[🏛️ governance/v1.0]
  G --> IT[ISSUE_TEMPLATE x5]
  G --> CM[Fichiers communauté x7]
  D --> LI[License]
  GV --> SC[create_v1.0.sh]
  R -.-> SRC[src/ 🟡]
  R -.-> TS[tests/ 🟡]
  style R fill:#003399,color:#fff
  style SRC fill:#b91c1c,color:#fff
  style TS fill:#b91c1c,color:#fff
```

## ✅ Suivi

- [x] Fichiers racine : README, ROADMAP, CHANGELOG, LICENSE
- [x] Modèles d'issues et de PR, CODEOWNERS
- [x] Fichiers communauté (conduite, contribution, sécurité, support)
- [x] Lot de gouvernance v1.0
- [ ] Renommer `CLAUSE.md` en `CLA.md`
- [ ] Corriger les liens relatifs (`.github/`, `docs/`)
- [ ] Supprimer `.gitkeep` d'`ISSUE_TEMPLATE/`
- [ ] Créer `LICENSES/`
- [ ] Ajouter code, tests, configuration et CI
- [ ] Ajouter spécification, ADR, modèle de menaces, guide et revue de sécurité
- [ ] Couverture ≥ 80 % mesurée
- [ ] Revue de sécurité signée
- [ ] Tag `v1.0.0` publié
