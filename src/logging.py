from __future__ import annotations

import logging
import sys

from src.constants import LOG_LEVEL, PROJECT_NAME

_handler: logging.Handler | None = None


class _Formatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        timestamp = self.formatTime(record, "%H:%M:%S")
        return f"{PROJECT_NAME} | {timestamp} | {record.levelname} | {record.name} | {record.getMessage()}"


def get_logger(name: str) -> logging.Logger:
    global _handler
    if _handler is None:
        _handler = logging.StreamHandler(sys.stderr)
        _handler.setFormatter(_Formatter())
    logger = logging.getLogger(name)
    logger.setLevel(LOG_LEVEL)
    logger.propagate = False
    if _handler not in logger.handlers:
        logger.addHandler(_handler)
    return logger
