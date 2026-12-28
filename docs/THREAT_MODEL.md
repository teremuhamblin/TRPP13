# 🎯 Modèle de menaces — TRPP13 v1.0

> Méthode : STRIDE sur le socle v1.0. Mise à jour à chaque phase.

## Actifs

| ID | Actif | Sensibilité |
|---|---|---|
| A1 | Code source et dépôt | Élevée |
| A2 | Configuration (JSON) | Moyenne |
| A3 | Journaux | Moyenne |
| A4 | Chaîne CI / releases | Élevée |
| A5 | Dépendances | Élevée |

## Frontières de confiance

```mermaid
flowchart LR
  U[👤 Utilisateur] -->|fichier JSON| P[trpp13]
  P -->|journaux| L[(Logs)]
  D[📦 Dépendances] --> P
  CI[⚙️ CI] -->|release| R[🚀 Artefacts]
  style P fill:#1d4ed8,color:#fff
```

## Menaces et parades

| ID | STRIDE | Menace | Parade | État |
|---|---|---|---|---|
| T1 | Tampering | Configuration malformée ou malveillante | Validation stricte, clés inconnues refusées | ✅ |
| T2 | Info. disclosure | Secrets écrits dans les journaux | `RedactFilter` | ✅ |
| T3 | Info. disclosure | Secrets commités dans le dépôt | `.gitignore`, revue, scan de secrets | 🟡 |
| T4 | Elevation | Dépendance vulnérable | `pip-audit` en CI | ✅ |
| T5 | Tampering | Workflow CI détourné | Permissions minimales, actions épinglées | 🟡 |
| T6 | Spoofing | Usurpation de mainteneur | Commits signés, CODEOWNERS, protection de branche | 🟡 |
| T7 | Repudiation | Absence de traçabilité | `Signed-off-by`, historique Git | ✅ |
| T8 | DoS | Fichier de configuration énorme | À borner (taille max) en v1.1 | 🔴 |
| T9 | Elevation | Émission radio non autorisée | Mode `simulation` par défaut, aucun mode réel | ✅ |

Légende : ✅ traitée · 🟡 partielle · 🔴 à traiter.

## Hypothèses

- Exécution locale, utilisateur de confiance, pas de service réseau en v1.0.
- Aucun contenu classifié dans le dépôt.

## Revue

Prochaine révision : v1.2 (cryptographie).
