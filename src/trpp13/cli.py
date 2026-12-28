"""Point d'entrée en ligne de commande."""
from __future__ import annotations

import argparse

from trpp13 import __version__
from trpp13.common.config import ConfigError, load_config
from trpp13.common.log import get_logger


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="trpp13", description="TRPP13")
    parser.add_argument("--version", action="store_true", help="affiche la version")
    parser.add_argument("--config", help="fichier de configuration JSON")
    args = parser.parse_args(argv)
    if args.version:
        print(f"TRPP13 {__version__}")
        return 0
    try:
        cfg = load_config(args.config)
    except ConfigError as exc:
        print(f"Erreur de configuration : {exc}")
        return 2
    get_logger(level=cfg.log_level).info("Démarrage node=%s mode=%s", cfg.node_id, cfg.mode)
    return 0
