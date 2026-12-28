# ADR-0001 — Socle Python sans dépendance d'exécution

- **Statut :** Accepté
- **Date :** 2026-12-28

## Contexte
La v1.0 pose les fondations d'un projet à forte exigence de sécurité et de licences (composants GPL/LGPL à venir).

## Décision
- Langage : Python ≥ 3.11.
- Aucune dépendance d'exécution en v1.0 (stdlib uniquement).
- Outils de développement isolés dans l'extra `dev` (pytest, pytest-cov, ruff, pip-audit).
- Mode `simulation` par défaut ; aucun mode d'émission réelle.

## Conséquences
- ✅ Surface d'attaque et risque de licence minimaux.
- ✅ Installation simple.
- ⚠️ Les dépendances (libsodium, GNU Radio, Codec2) arriveront en v1.2+ et exigeront une mise à jour de THIRD_PARTY_NOTICES.md.
- ⚠️ Si le projet migre vers C/Rust, cette ADR sera remplacée.
