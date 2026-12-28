# 🗂️ STRUCTURE — TRPP13

![Version](https://img.shields.io/badge/version-v1.0.0--dev-003399?style=for-the-badge)
![Mise à jour](https://img.shields.io/badge/mise%20à%20jour-2026--12--28-166534?style=for-the-badge)

> Arborescence du dépôt. ✅ livré · 🟡 à créer (phase indiquée). Cases à cocher à jour au 28/12/2026.

## 🧭 Sommaire

- [🌳 Arborescence](#-arborescence)
- [🧭 Rôle des dossiers](#-rôle-des-dossiers)
- [🔗 Dépendances entre modules](#-dépendances-entre-modules)
- [📏 Conventions](#-conventions)
- [✅ Suivi de création](#-suivi-de-création)

## 🌳 Arborescence

```text
TRPP13/
├── 📄 README.md                         ✅ Présentation principale
├── 🗺️ ROADMAP.md                        ✅ Feuille de route v1.0 → v2.0
├── 📜 CHANGELOG.md                      ✅ Historique des versions
├── 🗂️ STRUCTURE.md                      ✅ Ce fichier
├── ⚖️ LICENSE                           ✅ Licence privée ARMÉE
├── 📦 THIRD_PARTY_NOTICES.md            ✅ Composants tiers
├── 🤝 CLA.md                            ✅ Accord de contribution
├── 📝 CONTRIBUTING.md                   ✅ Guide de contribution
├── 🏆 CONTRIBUTORS.md                   ✅ Contributeurs
├── 🛡️ SECURITY.md                       ✅ Politique de sécurité
├── 🆘 SUPPORT.md                        ✅ Support
├── 📏 CODE_OF_CONDUCT.md                ✅ Code de conduite
├── 🐍 pyproject.toml                    ✅ Configuration du projet
├── 🐍 requirements.txt                  ✅ Dépendances (extra dev)
├── 🧪 Makefile                          ✅ install, test, lint, audit
├── 🙈 .gitignore                        ✅
├── 🧹 .editorconfig                     ✅
│
├── 📁 .github/
│   ├── 📄 PULL_REQUEST_TEMPLATE.md      ✅
│   ├── 📄 CODEOWNERS                    ✅
│   ├── 📁 ISSUE_TEMPLATE/
│   │   ├── bug_report.yml               ✅
│   │   ├── feature_request.yml          ✅
│   │   ├── question.yml                 ✅
│   │   ├── documentation.yml            ✅
│   │   └── config.yml                   ✅
│   └── 📁 workflows/
│       └── ci.yml                       ✅ lint + tests + audit
│
├── 📁 governance/
│   ├── 📄 README.md                     🟡 v1.0
│   ├── 📁 milestones/
│   │   └── v1.0-fondations.md           ✅
│   ├── 📁 issues/
│   │   └── v1.0-fondations.md           ✅
│   ├── 📁 releases/
│   │   └── v1.0.0.md                    ✅
│   └── 📁 scripts/
│       └── launch.sh                    ✅ milestone → issue → tag → release
│
├── 📁 config/
│   └── example.json                     ✅
│
├── 📁 docs/
│   ├── 📁 specs/
│   │   └── SPEC-001-fondations.md       ✅
│   ├── 📁 architecture/
│   │   └── ADR-0001-socle-python-stdlib.md ✅
│   ├── 📁 threat-model/
│   │   └── THREAT_MODEL.md              ✅
│   ├── 📁 guides/
│   │   └── getting-started.md           ✅
│   ├── 📁 security/
│   │   └── SECURITY_REVIEW_v1.0.md      ✅ à remplir et signer
│   └── 📁 standards/                    🟡 v1.7 (fiches NISP / STANAG publiques)
│
├── 📁 src/trpp13/
│   ├── __init__.py                      ✅ __version__
│   ├── cli.py                           ✅ Point d'entrée
│   ├── 📁 common/
│   │   ├── __init__.py                  ✅
│   │   ├── config.py                    ✅ Configuration validée
│   │   └── log.py                       ✅ Journaux avec masquage de secrets
│   ├── 📁 messaging/                    🟡 v1.1
│   ├── 📁 crypto/                       🟡 v1.2
│   ├── 📁 voice/                        🟡 v1.3
│   ├── 📁 radio/                        🟡 v1.4
│   ├── 📁 link/                         🟡 v1.5
│   ├── 📁 mesh/                         🟡 v1.6
│   └── 📁 interop/                      🟡 v1.7
│
├── 📁 sim/                              🟡 v1.4
│   ├── 📁 flowgraphs/
│   ├── 📁 channels/
│   └── 📁 scenarios/
│
├── 📁 tests/
│   ├── 📁 unit/
│   │   ├── test_config.py               ✅
│   │   └── test_log_cli.py              ✅
│   ├── 📁 integration/                  🟡 v1.4
│   ├── 📁 fuzz/                         🟡 v1.1
│   └── 📁 fixtures/                     🟡 v1.1
│
├── 📁 LICENSES/                         🟡 v1.0 (textes de licences tierces, SPDX)
└── 📁 tools/                            🟡 v1.9 (SBOM, vérification de licences, release)
```

## 🧭 Rôle des dossiers

| 📁 Dossier | 🎯 Rôle | 🗺️ Phase |
|---|---|---|
| `.github/` | Modèles, CI, propriétaires de code | v1.0 |
| `governance/` | Milestones, issues, releases et script de lancement | v1.0 |
| `config/` | Exemples de configuration | v1.0 |
| `docs/` | Spécifications, ADR, menaces, guides, revue de sécurité | v1.0 |
| `src/trpp13/common` | Configuration et journalisation | v1.0 |
| `src/trpp13/messaging` | Schémas de messages | v1.1 |
| `src/trpp13/crypto` | Cryptographie | v1.2 |
| `src/trpp13/voice` | Voix bas débit | v1.3 |
| `src/trpp13/radio` + `sim/` | Radio logicielle et canal | v1.4 |
| `src/trpp13/link` | Liaison HF | v1.5 |
| `src/trpp13/mesh` | Réseau maillé | v1.6 |
| `src/trpp13/interop` | Interopérabilité NISP | v1.7 |
| `tests/fuzz` + `tools/` | Résilience, durcissement | v1.8 – v1.9 |

## 🔗 Dépendances entre modules

```mermaid
flowchart TD
  CLI[cli ✅] --> CO[common ✅]
  M[messaging 🟡] --> C[crypto 🟡]
  C --> L[link 🟡]
  V[voice 🟡] --> R[radio 🟡]
  L --> R
  R --> S[(sim 🟡)]
  L --> N[mesh 🟡]
  N --> I[interop 🟡]
  M --> I
  CO -.-> M
  CO -.-> C
  CO -.-> R
  style CLI fill:#166534,color:#fff
  style CO fill:#166534,color:#fff
  style C fill:#b91c1c,color:#fff
  style R fill:#1d4ed8,color:#fff
```

## 📏 Conventions

- 🏷️ Fichiers en `snake_case` (Python) ou `kebab-case` (documents), versions en `vX.Y-theme.md` ou `vX.Y.Z.md`.
- 🧪 Chaque module de `src/` a son équivalent dans `tests/unit/`.
- 📦 Toute dépendance est déclarée dans `THIRD_PARTY_NOTICES.md` et `LICENSES/`.
- 🚫 Aucun contenu classifié ou à distribution contrôlée dans `docs/`, `fixtures/` ou `scenarios/`.
- 🔐 Aucune clé ni secret dans le dépôt (voir `.gitignore`).
- 📜 Tout changement notable est consigné dans `CHANGELOG.md`.
- 📁 Les dossiers vides contiennent un `.gitkeep`.

## ✅ Suivi de création

### Racine
- [x] README, ROADMAP, CHANGELOG, STRUCTURE
- [x] LICENSE, THIRD_PARTY_NOTICES, CLA
- [x] CONTRIBUTING, CONTRIBUTORS, SECURITY, SUPPORT, CODE_OF_CONDUCT
- [x] pyproject.toml, requirements.txt, Makefile, .gitignore, .editorconfig

### Dossiers v1.0
- [x] .github/ (modèles, CODEOWNERS, ci.yml)
- [x] governance/ (milestone, issue, release, launch.sh)
- [ ] governance/README.md
- [x] config/
- [x] docs/ (spec, ADR, menaces, guide, revue)
- [x] src/trpp13/common et cli
- [x] tests/unit
- [ ] LICENSES/

### Phases suivantes
- [ ] messaging (v1.1)
- [ ] crypto (v1.2)
- [ ] voice (v1.3)
- [ ] radio et sim (v1.4)
- [ ] link (v1.5)
- [ ] mesh (v1.6)
- [ ] interop (v1.7)
- [ ] tools (v1.9)

### Clôture v1.0
- [ ] Couverture ≥ 80 % mesurée (`make test`)
- [ ] Revue de sécurité signée
- [ ] Tag `v1.0.0` publié
