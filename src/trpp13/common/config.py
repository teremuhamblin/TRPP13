"""Chargement et validation de la configuration."""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

ALLOWED_MODES = ("simulation", "lab")


class ConfigError(ValueError):
    """Configuration invalide."""


@dataclass(frozen=True)
class Config:
    node_id: str = "node-001"
    mode: str = "simulation"
    log_level: str = "INFO"

    def __post_init__(self) -> None:
        if not self.node_id or not self.node_id.replace("-", "").replace("_", "").isalnum():
            raise ConfigError("node_id invalide (alphanumérique, '-' et '_' autorisés)")
        if self.mode not in ALLOWED_MODES:
            raise ConfigError(f"mode invalide : {self.mode!r} (attendu : {ALLOWED_MODES})")
        if self.log_level.upper() not in ("DEBUG", "INFO", "WARNING", "ERROR"):
            raise ConfigError(f"log_level invalide : {self.log_level!r}")


def load_config(path: str | Path | None = None) -> Config:
    """Charge un fichier JSON ; sans chemin, retourne la configuration par défaut."""
    if path is None:
        return Config()
    p = Path(path)
    if not p.is_file():
        raise ConfigError(f"fichier introuvable : {p}")
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ConfigError(f"JSON invalide : {exc}") from exc
    if not isinstance(data, dict):
        raise ConfigError("la configuration doit être un objet JSON")
    unknown = set(data) - {"node_id", "mode", "log_level"}
    if unknown:
        raise ConfigError(f"clés inconnues : {sorted(unknown)}")
    return Config(**data)
