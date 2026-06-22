"""Postgres connection and simple SQL helpers."""

from __future__ import annotations

import time
from collections.abc import Iterable, Sequence

import psycopg

from feeder.log import get_logger

logger = get_logger(__name__)


def connect_with_retry(
    database_url: str, *, attempts: int = 60, delay_s: float = 1.0
) -> psycopg.Connection:
    """Connect to Postgres, retrying for a bounded number of attempts."""

    last_err: Exception | None = None
    for attempt in range(1, attempts + 1):
        try:
            conn = psycopg.connect(database_url, autocommit=False)
            logger.debug("connected to postgres (attempt %d)", attempt)
            return conn
        except Exception as e:  # noqa: BLE001
            last_err = e
            logger.debug("connection attempt %d failed: %s", attempt, e)
            time.sleep(delay_s)

    raise RuntimeError("failed to connect to Postgres") from last_err


def execute_many(conn: psycopg.Connection, sql: str, params: Iterable[Sequence[object]]) -> None:
    """Execute a statement for many parameter sets in a single transaction."""

    with conn.cursor() as cur:
        cur.executemany(sql, params)  # ty: ignore[invalid-argument-type]
