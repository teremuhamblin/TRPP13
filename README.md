![TRPP13](assets/banner.svg)

[![Dependency Graph](https://github.com/teremuhamblin/TRPP13/actions/workflows/dependabot/update-graph/badge.svg)](https://github.com/teremuhamblin/TRPP13/actions/workflows/dependabot/update-graph)

<div align="center">

# 🎖️ TRPP13
### 📡 Communication & Transmission Militaire — Simulation & Prototypage

![Status](https://img.shields.io/badge/statut-en%20développement-orange?style=for-the-badge&logo=github)

---

![Version](https://img.shields.io/badge/version-v1.0.0--dev-003399?style=for-the-badge)
[![License](https://img.shields.io/badge/licence-ARMÉE%20(privée)-003399?style=for-the-badge)](LICENSE)
![Security](https://img.shields.io/badge/sécurité-by%20design-003399?style=for-the-badge&logo=letsencrypt)
![SDR](https://img.shields.io/badge/SDR-GNU%20Radio-003399?style=for-the-badge)
![Standards](https://img.shields.io/badge/standards-NATO%20NISP-003399?style=for-the-badge)
![Access](https://img.shields.io/badge/accès-sur%20autorisation-003399?style=for-the-badge)

---

**🪖 Simuler · 🔐 Chiffrer · 📻 Transmettre · 🛰️ Interopérer**

</div>

> 🛑 **Avis de non-affiliation** : TRPP13 est un projet civil, éducatif et de simulation. Il n'est ni officiel, ni approuvé, ni affilié au ministère des Armées, à l'Armée de Terre ou à l'OTAN.

---

## 🧭 Sommaire opérationnel

1. [🎯 Mission](#-mission)
2. [✨ Fonctionnalités](#-fonctionnalités)
3. [🧩 Architecture](#-architecture)
4. [🔄 Flux de transmission](#-flux-de-transmission)
5. [🛠️ Stack technique](#️-stack-technique)
6. [📚 Sources officielles](#-sources-officielles)
7. [🚀 Démarrage rapide](#-démarrage-rapide)
8. [🗂️ Structure du dépôt](#️-structure-du-dépôt)
9. [🗺️ Roadmap & Changelog](#️-roadmap--changelog)
10. [⚖️ Licence & composants tiers](#️-licence--composants-tiers)
11. [🛡️ Sécurité & éthique](#️-sécurité--éthique)
12. [🤝 Contribuer](#-contribuer)

---

## 🎯 Mission

TRPP13 est une plateforme **modulaire** de recherche, simulation et prototypage de chaînes de communication et de transmission de type militaire : messages tactiques, chiffrement, voix bas débit, radio logicielle et réseaux maillés.

| 🎖️ Pilier | 📝 Description | 🚦 Statut |
|---|---|---|
| 🔐 Sécurité | Chiffrement de bout en bout, gestion de clés | 🟡 Planifié |
| 📻 Radio | Simulation SDR HF/VHF/UHF | 🟡 Planifié |
| 🗣️ Voix | Codec bas débit | 🟡 Planifié |
| 🛰️ Interop | Alignement profils NATO NISP | 🟡 Planifié |
| 🕸️ Mesh | Réseau tolérant aux pertes | 🟡 Planifié |

> ⚠️ Aucun contenu classifié ni à distribution contrôlée n'est accepté dans ce dépôt.

## ✨ Fonctionnalités

- 📝 **Messagerie tactique** : schémas de messages et validation.
- 🔐 **Cryptographie** : chiffrement, signatures, gestion de clés.
- 🗣️ **Voix bas débit** : pipeline audio basé sur Codec2.
- 📻 **Radio logicielle** : flowgraphs GNU Radio et modèles de canal.
- 🕸️ **Réseau maillé** : routage tolérant aux pertes, store-and-forward.
- 🛰️ **Interopérabilité** : adaptateurs alignés sur les profils NISP.

---

## 🧩 Architecture

```mermaid
flowchart LR
  A[🪖 Opérateur] --> B[📝 Message tactique]
  B --> C{🔐 Crypto}
  C --> D[🗣️ Codec voix / 📦 Données]
  D --> E[📻 Modem SDR]
  E --> F((🌐 Canal HF/VHF/Mesh))
  F --> G[📻 Démodulation]
  G --> H{🔓 Déchiffrement}
  H --> I[🎖️ Destinataire]
  style C fill:#b91c1c,color:#fff
  style H fill:#b91c1c,color:#fff
  style F fill:#1d4ed8,color:#fff
  style A fill:#166534,color:#fff
  style I fill:#166534,color:#fff
```

## 🔄 Flux de transmission

```mermaid
sequenceDiagram
  participant E as 🪖 Émetteur
  participant C as 🔐 Crypto
  participant R as 📻 Radio
  participant D as 🎖️ Récepteur
  E->>C: Message + clé
  C->>R: Trame chiffrée
  R->>D: Transmission
  D-->>R: ACK
  R-->>E: Confirmation
```

---

## 🛠️ Stack technique

| 🧱 Brique | 🎯 Usage | 🔗 Source |
|---|---|---|
| 🐍 Python | Langage principal | [python.org](https://www.python.org) |
| 📻 GNU Radio | Radio logicielle | [gnuradio.org](https://www.gnuradio.org) |
| 🗣️ Codec2 | Voix bas débit | [github.com/drowe67/codec2](https://github.com/drowe67/codec2) |
| 📡 M17 / gr-m17 | Protocole radio numérique ouvert | [m17project.org](https://m17project.org) |
| 🕸️ Meshtastic | Maillage LoRa | [meshtastic.org](https://meshtastic.org) |
| 🔐 libsodium | Cryptographie moderne | [libsodium.org](https://libsodium.org) |
| 🔐 OpenSSL | TLS / PKI | [openssl.org](https://www.openssl.org) |

## 📚 Sources officielles

- 🏛️ [NATO — Standardization](https://www.nato.int/en/what-we-do/deterrence-and-defence/standardization) : définition des STANAG.
- 📖 [NATO NISP (ADatP-34)](https://nhqc3s.hq.nato.int/apps/nisp/NISP_Catalogue_02_APR_2026.pdf) : catalogue des standards d'interopérabilité (STANAG 5066 HF, STANAG 5516 Link 16).
- 🗃️ [NATO NSO](https://nso.nato.int) : bureau de normalisation OTAN.
- 🔎 [NISP Nation](https://nisp.nw3.dk) : fiches de référence des standards.
- ⚠️ Les documents STANAG 5516 sont à **distribution contrôlée** : TRPP13 ne s'appuie que sur les métadonnées publiques.

---

## 🚀 Démarrage rapide

> Prérequis : Python 3.11+, GNU Radio, accès autorisé au dépôt (voir [LICENSE](LICENSE)).

```bash
git clone https://github.com/<votre-compte>/TRPP13.git
cd TRPP13
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
make test
```

## 🗂️ Structure du dépôt

```text
TRPP13/
├── 📄 README.md · 🗺️ ROADMAP.md · 📜 CHANGELOG.md
├── ⚖️ LICENSE · 📦 THIRD_PARTY_NOTICES.md
├── 🤝 CLA.md · 📝 CONTRIBUTING.md · 🛡️ SECURITY.md
├── 🗂️ STRUCTURE.md
├── 📁 docs/   📁 src/trpp13/   📁 sim/   📁 tests/
└── 📁 tools/  📁 config/       📁 LICENSES/   📁 .github/
```

Détail complet : [STRUCTURE.md](STRUCTURE.md).

## 🗺️ Roadmap & Changelog

- 🗺️ [ROADMAP.md](ROADMAP.md) : v1.0 → v2.0 avec cases à cocher.
- 📜 [CHANGELOG.md](CHANGELOG.md) : historique des versions.

```mermaid
timeline
  title Jalons
  v1.0 : Fondations
  v1.3 : Voix & crypto
  v1.5 : Liaison HF
  v1.8 : Résilience
  v2.0 : Version stable
```

## ⚖️ Licence & composants tiers

- 🔒 Code TRPP13 : [licence privée ARMÉE](LICENSE), tous droits réservés.
- 📦 Composants tiers : licences propres, listées dans [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## 🛡️ Sécurité & éthique

- 🔒 Pas de données classifiées, pas de contournement de la réglementation radio.
- 📡 Émissions réelles : respecter les licences de fréquences (ANFR en France).
- 🐞 Vulnérabilités : signalement privé via [SECURITY.md](SECURITY.md).

## 🤝 Contribuer

Les contributions se font sur autorisation écrite.

1. 📖 Lire [CONTRIBUTING.md](CONTRIBUTING.md) et [CLA.md](CLA.md)
2. 🌿 Créer une branche `feat/...`
3. ✅ Ajouter des tests
4. 📬 Ouvrir une pull request

<div align="center">

**🎖️ Honneur · 📡 Fiabilité · 🔐 Confidentialité**

</div>


---

## 🎖️ Écosystème Défense

Ce dépôt fait partie de l’écosystème défense de **teremuhamblin**, articulé autour de [WebERA](https://github.com/teremuhamblin/WebERA) — voir aussi [docs/ECOSYSTEME-DEFENSE.md](https://github.com/teremuhamblin/WebERA/blob/main/docs/ECOSYSTEME-DEFENSE.md).

- 🛡️ [WebERA](https://github.com/teremuhamblin/WebERA) — cyberdéfense moderne : prévenir, détecter, répondre
- 🎯 [LTactic](https://github.com/teremuhamblin/LTactic)
- 🧠 [MantraLab](https://github.com/teremuhamblin/MantraLab)
- 🐆 [ServalFR](https://github.com/teremuhamblin/ServalFR)
- 🔵 [BLUETeam](https://github.com/teremuhamblin/BLUETeam)
- 🚀 [VLX-16S](https://github.com/teremuhamblin/VLX-16S)
- 🛰️ [TRPP13](https://github.com/teremuhamblin/TRPP13)
- 🏛️ [LegionUHD](https://github.com/teremuhamblin/LegionUHD)
- ⚙️ [VxWorks](https://github.com/teremuhamblin/VxWorks)
- 🔐 [zero-trust](https://github.com/teremuhamblin/zero-trust)
