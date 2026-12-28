# 📐 SPEC-001 — Fondations (v1.0)

| Champ | Valeur |
|---|---|
| Statut | ✅ Rédigée |
| Version cible | v1.0.0 |
| Date | 2026-12-28 |
| Auteur | [NOM / PSEUDO] |

## 1. Objet

Définir le socle de TRPP13 v1.0 : structure du dépôt, configuration, journalisation sûre, interface en ligne de commande, qualité et intégration continue. Aucune fonction de transmission n'est incluse (voir phases v1.1 et suivantes).

## 2. Périmètre

**Inclus :** paquet Python `trpp13`, module `common` (configuration, journalisation), CLI, tests, CI, documentation, modèle de menaces.
**Exclus :** messagerie, cryptographie, voix, radio, liaison, mesh, interopérabilité.

## 3. Exigences

| ID | Exigence | Vérification |
|---|---|---|
| FR-01 | Le paquet expose `__version__` = `1.0.0` | `test_cli_version` |
| FR-02 | `load_config()` sans chemin retourne la configuration par défaut | `test_default` |
| FR-03 | Un fichier JSON valide est chargé et validé | `test_load_ok` |
| FR-04 | Toute configuration invalide lève `ConfigError` (mode, node_id, log_level, clés inconnues, JSON, fichier absent) | `test_invalid`, `test_missing_file`, `test_bad_json`, `test_not_object` |
| FR-05 | Le mode par défaut est `simulation` ; aucun mode n'autorise l'émission radio réelle | `ALLOWED_MODES` |
| FR-06 | Les journaux masquent `key`, `token`, `secret`, `password` | `test_redaction` |
| FR-07 | `get_logger` est idempotent (pas de doublon de handlers) | `test_logger_idempotent` |
| FR-08 | La CLI retourne 0 en succès, 2 en erreur de configuration | `test_cli_*` |
| NFR-01 | Couverture de tests ≥ 80 % | `pytest --cov-fail-under=80` |
| NFR-02 | Zéro dépendance d'exécution (stdlib uniquement) | `pyproject.toml` |
| NFR-03 | Python ≥ 3.11 | CI matrice 3.11 / 3.12 |
| NFR-04 | Lint sans erreur (ruff) | CI |
| NFR-05 | Audit des dépendances sans faille connue | `pip-audit` en CI |

## 4. Interfaces

```text
trpp13 --version
trpp13 [--config chemin.json]
```

Format de configuration :

```json
{ "node_id": "alpha-1", "mode": "simulation", "log_level": "INFO" }
```

## 5. Architecture

```mermaid
flowchart LR
  CLI[cli.py] --> CFG[common/config.py]
  CLI --> LOG[common/log.py]
  CFG --> ERR[[ConfigError]]
  style CLI fill:#1d4ed8,color:#fff
  style ERR fill:#b91c1c,color:#fff
```

## 6. Critères d'acceptation

- [ ] FR-01 à FR-08 vérifiées par des tests verts
- [ ] NFR-01 à NFR-05 validées en CI
- [ ] Revue de sécurité signée ([SECURITY_REVIEW_v1.0.md](../security/SECURITY_REVIEW_v1.0.md))
- [ ] Documentation à jour

## 7. Hors champ et évolutions

Messagerie (v1.1), cryptographie (v1.2). Voir [ROADMAP.md](../../ROADMAP.md).
