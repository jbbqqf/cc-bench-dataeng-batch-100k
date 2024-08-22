"""Tiny logging helper so every entrypoint logs the same way.

We deliberately keep this dependency-free (no structlog) -- Cloud Logging parses
the ``severity`` + JSON payload fine on its own.
"""
from __future__ import annotations

import json
import logging
import sys

_CONFIGURED = False


class _JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        payload = {
            "severity": record.levelname,
            "message": record.getMessage(),
            "logger": record.name,
        }
        if record.exc_info:
            payload["exception"] = self.formatException(record.exc_info)
        # attach any extra dict the caller passed via logger.info(..., extra={"ctx": {...}})
        ctx = getattr(record, "ctx", None)
        if ctx:
            payload.update(ctx)
        return json.dumps(payload)


def get_logger(name: str, level: int = logging.INFO) -> logging.Logger:
    global _CONFIGURED
    logger = logging.getLogger(name)
    if not _CONFIGURED:
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(_JsonFormatter())
        root = logging.getLogger()
        root.handlers[:] = [handler]
        root.setLevel(level)
        _CONFIGURED = True
    logger.setLevel(level)
    return logger
