# 🗂️ STRUCTURE — TRPP13

> Arborescence complète du dépôt. Cases à cocher : `[x]` créé, `[ ]` à créer.

## 🌳 Arborescence

```text
TRPP13/
├── 📄 README.md                      # Présentation principale
├── 🗺️ ROADMAP.md                     # Feuille de route v1.0 → v2.0
├── 📜 CHANGELOG.md                   # Historique des versions
├── ⚖️ LICENSE                        # Licence privée ARMÉE
├── 📦 THIRD_PARTY_NOTICES.md         # Composants tiers
├── 🤝 CLA.md                         # Accord de contribution
├── 📝 CONTRIBUTING.md                # Guide de contribution
├── 🛡️ SECURITY.md                    # Signalement de vulnérabilités
├── 🗂️ STRUCTURE.md                   # Ce fichier
├── 🧪 Makefile                       # Cibles : build, test, lint, sim
├── 🐍 requirements.txt               # Dépendances Python
├── 🐍 pyproject.toml                 # Configuration du projet
├── 🙈 .gitignore
├── 🧹 .editorconfig
├── 📁 LICENSES/                      # Textes de licences tierces (SPDX)
├── 📁 docs/
│   ├── 📁 specs/                     # Spécifications (messages, trames, protocoles)
│   ├── 📁 architecture/              # Diagrammes Mermaid, décisions (ADR)
│   ├── 📁 threat-model/              # Modèle de menaces
│   ├── 📁 standards/                 # Fiches NISP / STANAG (métadonnées publiques)
│   └── 📁 guides/                    # Guides d'installation et d'usage
├── 📁 src/trpp13/
│   ├── 📁 messaging/                 # Formats et validation de messages tactiques
│   ├── 📁 crypto/                    # Chiffrement, signatures, gestion de clés
│   ├── 📁 voice/                     # Intégration Codec2
│   ├── 📁 radio/                     # Modem, interface SDR
│   ├── 📁 link/                      # Couche liaison HF (inspirée STANAG 5066)
│   ├── 📁 mesh/                      # Maillage, store-and-forward
│   ├── 📁 interop/                   # Adaptateurs NISP, passerelles
│   └── 📁 common/                    # Utilitaires, journalisation, configuration
├── 📁 sim/
│   ├── 📁 flowgraphs/                # Flowgraphs GNU Radio (.grc)
│   ├── 📁 channels/                  # Modèles de canal HF/VHF/UHF
│   └── 📁 scenarios/                 # Scénarios de simulation
├── 📁 tests/
│   ├── 📁 unit/
│   ├── 📁 integration/
│   ├── 📁 fuzz/                      # Fuzzing des parseurs
│   └── 📁 fixtures/                  # Données de test (non sensibles)
├── 📁 tools/                         # Scripts : SBOM, vérif. licences, release
├── 📁 config/                        # Exemples de configuration
└── 📁 .github/
    ├── 📁 workflows/                 # CI : tests, lint, scan de dépendances
    ├── 📁 ISSUE_TEMPLATE/
    ├── 📄 PULL_REQUEST_TEMPLATE.md
    └── 📄 CODEOWNERS
```

## 🧭 Rôle des dossiers

| 📁 Dossier | 🎯 Rôle | 🗺️ Phase roadmap |
|---|---|---|
| `docs/` | Spécifications, architecture, menaces | v1.0 |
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
  M[messaging] --> C[crypto]
  C --> L[link]
  V[voice] --> R[radio]
  L --> R
  R --> S[(sim)]
  L --> N[mesh]
  N --> I[interop]
  M --> I
  CO[common] -.-> M
  CO -.-> C
  CO -.-> R
  style C fill:#b91c1c,color:#fff
  style R fill:#1d4ed8,color:#fff
  style I fill:#166534,color:#fff
```

## 📏 Conventions

- 🏷️ Fichiers et dossiers en `kebab-case` ou `snake_case` (Python).
- 🧪 Chaque module de `src/` a son équivalent dans `tests/unit/`.
- 📦 Toute dépendance est déclarée dans `THIRD_PARTY_NOTICES.md` et `LICENSES/`.
- 🚫 Aucun contenu classifié ou à distribution contrôlée dans `docs/`, `fixtures/` ou `scenarios/`.
- 🔐 Aucune clé ni secret dans le dépôt (voir `.gitignore`).
- 📜 Chaque changement notable est consigné dans `CHANGELOG.md`.

## ✅ Suivi de création

- [x] README.md
- [x] ROADMAP.md
- [x] CHANGELOG.md
- [x] LICENSE
- [x] THIRD_PARTY_NOTICES.md
- [x] CLA.md
- [x] CONTRIBUTING.md
- [x] STRUCTURE.md
- [ ] SECURITY.md
- [ ] LICENSES/
- [ ] docs/
- [ ] src/trpp13/
- [ ] sim/
- [ ] tests/
- [ ] tools/
- [ ] config/
- [ ] .github/
- [ ] Makefile, requirements.txt, pyproject.toml
- [ ] .gitignore, .editorconfig
