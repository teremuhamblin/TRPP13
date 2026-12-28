# 🤝 CONTRIBUER À TRPP13

![Contributions](https://img.shields.io/badge/contributions-sur%20autorisation-003399?style=for-the-badge)
![CLA](https://img.shields.io/badge/CLA-requis-003399?style=for-the-badge)
![Commits](https://img.shields.io/badge/commits-Conventional-003399?style=for-the-badge)

Merci de votre intérêt pour TRPP13. Le projet est sous [licence privée](LICENSE) : les contributions sont acceptées **sur invitation ou autorisation écrite** du Titulaire, après acceptation du [CLA](docs/License/CLA.md).

## 🧭 Sommaire

1. [📜 Règles d'or](#-règles-dor)
2. [🚀 Premiers pas](#-premiers-pas)
3. [🔄 Flux de contribution](#-flux-de-contribution)
4. [🌿 Branches et commits](#-branches-et-commits)
5. [🧪 Qualité et tests](#-qualité-et-tests)
6. [📦 Dépendances et licences](#-dépendances-et-licences)
7. [🔐 Sécurité](#-sécurité)
8. [✅ Checklist de pull request](#-checklist-de-pull-request)
9. [🏆 Reconnaissance](#-reconnaissance)

## 📜 Règles d'or

- 🚫 **Aucun contenu classifié**, à diffusion restreinte ou à distribution contrôlée (dont les documents STANAG à accès restreint).
- 🔑 Aucun secret, clé ou jeton dans le code, les tests ou l'historique Git.
- 📡 Simulation par défaut : aucune émission radio réelle non autorisée (ANFR/ARCEP).
- 🤝 Respect du [Code de conduite](.github/CODE_OF_CONDUCT.md).
- ✍️ Acceptation du [CLA](Cdocs/License/CLA.md) obligatoire avant tout merge.

## 🚀 Premiers pas

1. 📩 Demandez l'accès au Titulaire (voir [SUPPORT.md](.github/SUPPORT.md)).
2. 📖 Lisez [README.md](README.md), [STRUCTURE.md](docs/STRUCTURE.md) et [ROADMAP.md](ROADMAP.md).
3. 🔎 Choisissez ou ouvrez un ticket avant de coder.
4. 🛠️ Installez l'environnement :

```bash
git clone https://github.com/<votre-compte>/TRPP13.git
cd TRPP13
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
make test
```

## 🔄 Flux de contribution

```mermaid
flowchart LR
  A[🎫 Ticket] --> B[🌿 Branche]
  B --> C[💻 Code + tests]
  C --> D[📬 Pull request]
  D --> E{🔍 Revue}
  E -->|✅| F[🚀 Merge]
  E -->|🔁| C
  style F fill:#166534,color:#fff
  style E fill:#1d4ed8,color:#fff
```

## 🌿 Branches et commits

| Préfixe | Usage |
|---|---|
| `feat/` | Nouvelle fonctionnalité |
| `fix/` | Correction de bug |
| `docs/` | Documentation |
| `test/` | Tests |
| `refactor/` | Refactorisation |
| `chore/` | Outillage, CI |
| `security/` | Correctif de sécurité (après coordination privée) |

Messages de commit : [Conventional Commits](https://www.conventionalcommits.org/fr/v1.0.0/).

```text
feat(crypto): ajoute la rotation des clés
fix(link): corrige la retransmission ARQ
docs(readme): met à jour le démarrage rapide
```

Chaque commit porte la mention `Signed-off-by: Prénom NOM <email>` (`git commit -s`).

## 🧪 Qualité et tests

- 🧪 Couverture cible : ≥ 80 % sur le code modifié.
- 🧹 Linter et formateur sans erreur (`make lint`).
- 🔁 Un test d'équivalent dans `tests/unit/` pour chaque module de `src/trpp13/`.
- 🐞 Parseurs : ajouter un cas de fuzzing dans `tests/fuzz/`.
- 📚 Documenter toute API publique.
- 📜 Ajouter une ligne dans [CHANGELOG.md](CHANGELOG.md) sous `[Unreleased]`.

## 📦 Dépendances et licences

- Toute nouvelle dépendance est déclarée dans [THIRD_PARTY_NOTICES.md](docs/License/THIRD_PARTY_NOTICES.md) avec sa licence et son texte dans `LICENSES/`.
- Les licences copyleft (GPL, LGPL) exigent l'accord préalable du Titulaire.
- Ne copiez jamais de code sans en connaître la licence et la compatibilité.

## 🔐 Sécurité

- 🐞 Une faille se signale en **privé** : [SECURITY.md](.github/SECURITY.md).
- 🔐 Utilisez uniquement les primitives éprouvées (libsodium, OpenSSL) : aucune cryptographie maison.

## ✅ Checklist de pull request

- [ ] Ticket lié
- [ ] Branche et commits conformes
- [ ] Tests ajoutés et verts
- [ ] Lint OK
- [ ] Documentation mise à jour
- [ ] CHANGELOG mis à jour
- [ ] THIRD_PARTY_NOTICES mis à jour si nécessaire
- [ ] Aucun contenu sensible ni secret
- [ ] Mention d'acceptation du CLA et `Signed-off-by`

Mention à copier dans la pull request :

```text
J'ai lu et j'accepte l'Accord de Contribution TRPP13 v1.0.
Signed-off-by: Prénom NOM <email>
```

## 🏆 Reconnaissance

Les contributeurs sont listés dans [CONTRIBUTORS.md](.github/CONTRIBUTORS.md) avec leur accord.

---
Voir aussi : [SUPPORT.md](.github/SUPPORT.md) · [LICENSE](LICENSE) · [CLA.md](docs/License/CLA.md)
