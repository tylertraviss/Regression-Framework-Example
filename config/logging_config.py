"""Centralized logging configuration for the test framework."""

import logging
import os
from pathlib import Path

from config.settings import LOG_LEVEL, LOG_FORMAT, LOG_DATE_FORMAT, LOG_DIR, LOG_FILE


def setup_logging(
    level: str | int | None = None,
    log_file: str | None = None,
    console: bool = True,
) -> None:
    """
    Configure root logger with optional console and file handlers.
    Call once at session start (e.g. in conftest.py).
    """
    level = level or LOG_LEVEL
    if isinstance(level, str):
        level = getattr(logging, level.upper(), logging.DEBUG)

    root = logging.getLogger()
    root.setLevel(level)
    # Avoid duplicate handlers when pytest collects multiple times
    if root.handlers:
        return

    formatter = logging.Formatter(LOG_FORMAT, datefmt=LOG_DATE_FORMAT)

    if console:
        ch = logging.StreamHandler()
        ch.setLevel(level)
        ch.setFormatter(formatter)
        root.addHandler(ch)

    log_path = log_file or LOG_FILE
    if log_path:
        Path(log_path).parent.mkdir(parents=True, exist_ok=True)
        fh = logging.FileHandler(log_path, encoding="utf-8")
        fh.setLevel(level)
        fh.setFormatter(formatter)
        root.addHandler(fh)
