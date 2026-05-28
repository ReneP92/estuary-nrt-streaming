"""Domain generators for stock-market themed datasets."""

from __future__ import annotations

import random
import uuid
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta


@dataclass(frozen=True)
class Venue:
    mic: str
    name: str
    country: str


@dataclass(frozen=True)
class Instrument:
    symbol: str
    name: str
    asset_class: str
    currency: str
    venue_mic: str


@dataclass(frozen=True)
class Portfolio:
    owner: str
    base_currency: str


def seed_venues() -> list[Venue]:
    return [
        Venue(mic="XNYS", name="New York Stock Exchange", country="US"),
        Venue(mic="XNAS", name="NASDAQ", country="US"),
        Venue(mic="XLON", name="London Stock Exchange", country="GB"),
        Venue(mic="XTKS", name="Tokyo Stock Exchange", country="JP"),
        Venue(mic="XCME", name="CME Group", country="US"),
    ]


_ASSET_CLASSES = ["STOCK", "BOND", "ETF", "COMMODITY"]
_CURRENCIES = ["USD", "EUR", "GBP", "JPY"]


def seed_instruments(n: int, *, rng: random.Random) -> list[Instrument]:
    venues = [v.mic for v in seed_venues()]
    out: list[Instrument] = []
    for i in range(n):
        asset_class = rng.choice(_ASSET_CLASSES)
        venue_mic = rng.choice(venues)
        currency = rng.choice(_CURRENCIES)
        symbol = f"SYM{i:04d}"
        name = f"{asset_class} Instrument {i:04d}"
        out.append(
            Instrument(
                symbol=symbol,
                name=name,
                asset_class=asset_class,
                currency=currency,
                venue_mic=venue_mic,
            )
        )
    return out


def seed_portfolios(n: int, *, rng: random.Random) -> list[Portfolio]:
    out: list[Portfolio] = []
    for i in range(n):
        out.append(Portfolio(owner=f"trader_{i:02d}", base_currency=rng.choice(_CURRENCIES)))
    return out


def next_price_bar(
    *, rng: random.Random, base: float, ts: datetime
) -> tuple[datetime, float, float, float, float, int]:
    drift = rng.uniform(-0.5, 0.5)
    o = max(0.01, base + drift)
    h = o + abs(rng.uniform(0, 1.5))
    low = max(0.01, o - abs(rng.uniform(0, 1.5)))
    c = max(0.01, low + rng.random() * (h - low))
    v = int(rng.uniform(1_000, 50_000))
    return ts, o, h, low, c, v


def next_trade(
    *,
    rng: random.Random,
    instrument_id: int,
    portfolio_id: int,
    venue_id: int,
    ts: datetime,
    mid_price: float,
) -> tuple[str, int, int, int, datetime, str, float, float]:
    side = rng.choice(["BUY", "SELL"])
    qty = round(rng.uniform(1, 500), 6)
    px = round(max(0.01, mid_price + rng.uniform(-0.25, 0.25)), 6)
    return (
        str(uuid.uuid4()),
        portfolio_id,
        instrument_id,
        venue_id,
        ts,
        side,
        qty,
        px,
    )


def utcnow_floor_seconds() -> datetime:
    now = datetime.now(UTC)
    return now.replace(microsecond=0)


def backfill_timestamps(count: int, *, step_seconds: int = 5) -> list[datetime]:
    end = utcnow_floor_seconds()
    start = end - timedelta(seconds=step_seconds * count)
    return [start + timedelta(seconds=step_seconds * i) for i in range(count)]
