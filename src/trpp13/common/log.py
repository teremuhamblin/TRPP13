"""Journalisation sûre : masque les secrets courants."""
from __future__ import annotations

import logging
import re

_SECRET = re.compile(r"(?i)(key|token|secret|password)\s*[=:]\s*\S+")


class RedactFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        record.msg = _SECRET.sub(lambda m: f"{m.group(1)}=***", str(record.msg))
        return True


def get_logger(name: str = "trpp13", level: str = "INFO") -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(level.upper())
    if not any(isinstance(f, RedactFilter) for f in logger.filters):
        logger.addFilter(RedactFilter())
    if not logger.handlers:
        h = logging.StreamHandler()
        h.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s"))
        logger.addHandler(h)
    return logger
