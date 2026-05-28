"""Configuration loaded from environment variables."""

from __future__ import annotations

import os


def _get_int(name: str, default: int) -> int:
    raw = os.getenv(name)
    if raw is None or raw.strip() == "":
        return default
    return int(raw)


class Settings:
    """Runtime settings for the feeder."""

    def __init__(self) -> None:
        self.database_url = os.environ["DATABASE_URL"]
        self.feed_interval_seconds = _get_int("FEED_INTERVAL_SECONDS", 2)
        self.random_seed = _get_int("RANDOM_SEED", 1337)
        self.seed_instruments = _get_int("SEED_INSTRUMENTS", 40)
        self.seed_portfolios = _get_int("SEED_PORTFOLIOS", 5)
        self.prices_per_tick = _get_int("PRICES_PER_TICK", 10)
        self.trades_per_tick = _get_int("TRADES_PER_TICK", 5)
