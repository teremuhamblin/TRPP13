# 🛡️ POLITIQUE DE SÉCURITÉ
## TRPP13

> TRPP13 est un projet civil, éducatif et de simulation. Cette politique encadre le signalement et le traitement des vulnérabilités.

## 📦 Versions supportées

| Version | Support sécurité |
|---|---|
| v1.x (dernière version mineure) | ✅ Correctifs |
| v1.x (versions mineures antérieures) | ❌ Non supportée |
| `main` (développement) | 🟡 Au mieux |
| v2.0 (LTS, une fois publiée) | ✅ Correctifs |

## 🐞 Signaler une vulnérabilité

🚫 **N'ouvrez jamais de ticket public** pour une faille de sécurité.

1. 📧 Écrivez à **TheMadDoG.tmdg** (objet : `[TRPP13-SECURITY] <résumé>`), ou utilisez le signalement privé de vulnérabilités du dépôt (*Security → Report a vulnerability*) s'il est activé.
2. 🔐 Si possible, chiffrez votre message avec la clé PGP : `[empreinte PGP]`.
3. 📝 Incluez :
   - version ou commit concerné ;
   - description et impact ;
   - étapes de reproduction ou preuve de concept minimale ;
   - correctif proposé (facultatif) ;
   - vos coordonnées et si vous souhaitez être crédité.

## ⏱️ Délais de traitement

| Étape | Délai cible |
|---|---|
| 📬 Accusé de réception | 5 jours ouvrés |
| 🔎 Évaluation et gravité | 15 jours |
| 🛠️ Correctif (gravité critique/haute) | 30 jours |
| 🛠️ Correctif (gravité moyenne/basse) | 90 jours |
| 📢 Divulgation coordonnée | Après correctif, d'un commun accord |

Ces délais sont des objectifs, non des garanties.

## 🎯 Périmètre

**Dans le périmètre :**
- 🔐 Cryptographie : mauvaise utilisation des primitives, gestion de clés, génération d'aléa.
- 📝 Parseurs de messages et de trames (dépassements, déni de service, injection).
- 📻 Couches radio, liaison et mesh : rejeu, usurpation, contournement d'authentification.
- 📦 Chaîne d'approvisionnement : dépendances vulnérables, secrets dans le dépôt.
- 🛠️ Scripts, CI et configuration livrés dans ce dépôt.

**Hors périmètre :**
- Vulnérabilités des composants tiers (GNU Radio, Codec2, libsodium, OpenSSL, etc.) : à signaler à leurs mainteneurs, sauf mauvaise intégration dans TRPP13.
- Ingénierie sociale, attaques physiques, déni de service volumétrique.
- Systèmes ou infrastructures de tiers, réels ou opérationnels.
- Résultats de scanners automatiques sans impact démontré.

## 🤝 Règles de la recherche responsable

- ✅ Testez uniquement sur vos propres installations et en simulation.
- ✅ Limitez l'accès aux données au strict nécessaire pour prouver la faille.
- 🚫 Aucune émission radio réelle non autorisée (réglementation ANFR/ARCEP).
- 🚫 Aucune exfiltration, destruction ou publication de données.
- 🚫 Ne divulguez pas la faille avant correctif ou accord.
- ⚖️ Les recherches de bonne foi respectant cette politique ne feront pas l'objet de poursuites de la part du Titulaire, sans préjudice des droits de tiers et de la loi.

## 🔐 Principes de sécurité du projet

- 🧱 Sécurité dès la conception et modèle de menaces dans `docs/threat-model/`.
- 🔑 Aucune clé, jeton ou secret dans le dépôt ; secrets via variables d'environnement ou coffre dédié.
- 🔐 Primitives cryptographiques éprouvées uniquement (libsodium, OpenSSL) : aucune cryptographie maison.
- 🧪 Fuzzing des parseurs (`tests/fuzz/`) et tests de sécurité en CI.
- 📦 Analyse des dépendances et SBOM à chaque release.
- 🚫 Aucun contenu classifié ou à distribution contrôlée dans le dépôt.

## 🚨 Contenu sensible déposé par erreur

Si vous constatez la présence de contenu classifié, à diffusion restreinte, de données personnelles ou de secrets dans le dépôt, signalez-le **en privé** selon la procédure ci-dessus. Le Titulaire le retirera et purgera l'historique Git.

## 📜 Crédits et divulgation

Avec votre accord, les chercheurs sont remerciés dans le [CHANGELOG.md](CHANGELOG.md) (rubrique 🔐 Security) et dans un fichier `AUTHORS`. Aucun programme de récompense financière n'existe à ce jour.

## 🔗 Documents liés

- ⚖️ [LICENSE](LICENSE)
- 📦 [THIRD_PARTY_NOTICES.md](docs/License/THIRD_PARTY_NOTICES.md)
- 🤝 [CONTRIBUTING.md](.github/CONTRIBUTING.md)
- 🗂️ [STRUCTURE.md](docs/STRUCTURE.md)

*Dernière mise à jour : 2026-12-28*
