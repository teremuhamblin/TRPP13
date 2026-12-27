###### README.md >> markdown
# ARMÉE DE TERRE 

<div align="center">

## 🎖️ TRPP13
### 📡 Communication & Transmission Militaire — Open Source

![Status](https://img.shields.io/badge/statut-en%20développement-orange?style=for-the-badge&logo=github)

---

![Version](https://img.shields.io/badge/version-v1.0.0--dev-003399?style=for-the-badge)
![License](https://img.shields.io/badge/licence-ARMEE-003399?style=for-the-badge)
![Security](https://img.shields.io/badge/sécurité-by%20design-003399?style=for-the-badge&logo=letsencrypt)
![SDR](https://img.shields.io/badge/SDR-GNU%20Radio-003399?style=for-the-badge)
![Standards](https://img.shields.io/badge/standards-NATO%20NISP-003399?style=for-the-badge)
![PRs](https://img.shields.io/badge/PRs-welcome-003399?style=for-the-badge)

---

**🪖 Simuler · 🔐 Chiffrer · 📻 Transmettre · 🛰️ Interopérer**

</div>

---

## 🧭 Sommaire opérationnel

1. [🎯 Mission](#-mission)
2. [🧩 Architecture](#-architecture)
3. [🔄 Flux de transmission](#-flux-de-transmission)
4. [🛠️ Stack open source](#️-stack-open-source)
5. [📚 Sources officielles](#-sources-officielles)
6. [🚀 Démarrage rapide](#-démarrage-rapide)
7. [🗂️ Structure du dépôt](#️-structure-du-dépôt)
8. [🗺️ Roadmap & Changelog](#️-roadmap--changelog)
9. [🛡️ Sécurité & éthique](#️-sécurité--éthique)
10. [🤝 Contribuer](#-contribuer)

---

## 🎯 Mission

TRPP13 est une plateforme **modulaire et open source** de recherche, simulation et prototypage de chaînes de communication et de transmission de type militaire : messages tactiques, chiffrement, voix bas débit, radio logicielle et réseaux maillés.

| 🎖️ Pilier | 📝 Description | 🚦 Statut |
|---|---|---|
| 🔐 Sécurité | Chiffrement de bout en bout, gestion de clés | 🟡 Planifié |
| 📻 Radio | Simulation SDR HF/VHF/UHF | 🟡 Planifié |
| 🗣️ Voix | Codec bas débit | 🟡 Planifié |
| 🛰️ Interop | Alignement profils NATO NISP | 🟡 Planifié |
| 🕸️ Mesh | Réseau tolérant aux pertes | 🟡 Planifié |

> ⚠️ Projet **civil, éducatif et de simulation**. Aucun contenu classifié ni à distribution contrôlée.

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
  participant 🪖 as Émetteur
  participant 🔐 as Crypto
  participant 📻 as Radio
  participant 🎖️ as Récepteur
  🪖->>🔐: Message + clé
  🔐->>📻: Trame chiffrée
  📻->>🎖️: Transmission
  🎖️-->>📻: ACK
  📻-->>🪖: Confirmation
```

---

## 🛠️ Stack open source

| 🧱 Brique | 🎯 Usage | 🔗 Source |
|---|---|---|
| 📻 GNU Radio | Radio logicielle | [gnuradio.org](https://www.gnuradio.org) |
| 🗣️ Codec2 | Voix bas débit | [github.com/drowe67/codec2](https://github.com/drowe67/codec2) |
| 📡 M17 / gr-m17 | Protocole radio numérique ouvert | [m17project.org](https://m17project.org) |
| 🕸️ Meshtastic | Maillage LoRa | [meshtastic.org](https://meshtastic.org) |
| 🔐 libsodium | Cryptographie moderne | [libsodium.org](https://libsodium.org) |
| 🔐 OpenSSL | TLS / PKI | [openssl.org](https://www.openssl.org) |

## 📚 Sources officielles

- 🏛️ [NATO — Standardization](https://www.nato.int/en/what-we-do/deterrence-and-defence/standardization) : définition des STANAG.
- 📖 [NATO NISP (ADatP-34)](https://nhqc3s.hq.nato.int/apps/nisp/NISP_Catalogue_02_APR_2026.pdf) : catalogue des standards d'interopérabilité (AComP-5066 / STANAG 5066 HF, ATDLP-5.16 / STANAG 5516 Link 16).
- 🗃️ [NATO NSO](https://nso.nato.int) : bureau de normalisation OTAN.
- 🔎 [NISP Nation](https://nisp.nw3.dk) : fiches de référence des standards.
- ⚠️ Les documents STANAG 5516 sont à **distribution contrôlée** (ASSIST) : TRPP13 ne s'appuie que sur les métadonnées publiques.

---

## 🚀 Démarrage rapide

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
├── 📄 README.md
├── 📜 CHANGELOG.md
├── 🗺️ ROADMAP.md
├── 📁 docs/        # spécifications & sources
├── 📁 src/         # crypto, codec, radio, mesh
├── 📁 sim/         # flowgraphs GNU Radio
├── 📁 tests/
└── 📁 .github/     # CI, templates
```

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

## 🛡️ Sécurité & éthique

- 🔒 Pas de données classifiées, pas de contournement de réglementation radio.
- 📡 Émissions réelles : respecter les licences de fréquences (ANFR en France).
- 🐞 Vulnérabilités : ouvrir un signalement privé via `SECURITY.md`.

## 🤝 Contribuer

1. 🍴 Fork
2. 🌿 Branche `feat/...`
3. ✅ Tests
4. 📬 Pull request

<div align="center">

**🎖️ Honneur · 📡 Fiabilité · 🔐 Confidentialité**

</div>
