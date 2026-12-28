# 🚀 Guide de démarrage — TRPP13 v1.0

## Prérequis

- Python 3.11 ou plus
- Git, accès autorisé au dépôt (voir [LICENSE](../../LICENSE))

## Installation

```bash
git clone https://github.com/<votre-compte>/TRPP13.git
cd TRPP13
python -m venv .venv && source .venv/bin/activate   # Windows : .venv\Scripts\activate
python -m pip install -r requirements.txt
```

## Vérifier l'installation

```bash
trpp13 --version     # TRPP13 1.0.0
make test            # tests + couverture ≥ 80 %
make lint
make audit
```

## Configuration

Créez `config/example.json` :

```json
{ "node_id": "alpha-1", "mode": "simulation", "log_level": "INFO" }
```

```bash
trpp13 --config config/example.json
```

| Clé | Valeurs | Défaut |
|---|---|---|
| `node_id` | alphanumérique, `-`, `_` | `node-001` |
| `mode` | `simulation`, `lab` | `simulation` |
| `log_level` | DEBUG, INFO, WARNING, ERROR | `INFO` |

## Codes de sortie

| Code | Sens |
|---|---|
| 0 | Succès |
| 2 | Erreur de configuration |

## Dépannage

| Symptôme | Cause probable | Solution |
|---|---|---|
| `clés inconnues` | Faute de frappe dans le JSON | Utiliser uniquement les 3 clés ci-dessus |
| `mode invalide` | Mode non prévu | `simulation` ou `lab` |
| `command not found: trpp13` | Environnement non activé | Activer `.venv` puis réinstaller |

Aide : [SUPPORT.md](../../SUPPORT.md).
