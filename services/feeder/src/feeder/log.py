"""Shared logging configuration for the feeder package."""

from __future__ import annotations

import logging
import os
import sys

_CONFIGURED = False

LOG_FORMAT = "%(asctime)s %(levelname)-8s [%(name)s] %(message)s"
LOG_DATE_FORMAT = "%Y-%m-%dT%H:%M:%S%z"


def configure_logging(*, level: str | None = None) -> None:
    """Set up root logger with a stdout StreamHandler.

    Safe to call multiple times; only configures on the first invocation.
    The log level is resolved from (in priority order):
      1. The *level* argument
      2. The LOG_LEVEL environment variable
      3. Default: INFO
    """
    global _CONFIGURED  # noqa: PLW0603
    if _CONFIGURED:
        return

    resolved_level = (level or os.getenv("LOG_LEVEL", "INFO")).upper()

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(logging.Formatter(fmt=LOG_FORMAT, datefmt=LOG_DATE_FORMAT))

    root = logging.getLogger()
    root.setLevel(resolved_level)
    root.addHandler(handler)

    _CONFIGURED = True


def get_logger(name: str | None = None) -> logging.Logger:
    """Return a logger scoped to *name* (defaults to 'feeder')."""
    return logging.getLogger(name or "feeder")
