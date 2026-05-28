"""Seed and periodically update market datasets in Postgres."""

from __future__ import annotations

import random
import time

from psycopg.rows import tuple_row

from feeder.config import Settings
from feeder.db import connect_with_retry, execute_many
from feeder.domain import generate
from feeder.domain.sql import (
    INSTRUMENT_NAME_UPDATE,
    INSTRUMENT_UPSERT,
    PORTFOLIO_INSERT,
    PRICE_INSERT,
    TRADE_INSERT,
    VENUE_NAME_UPDATE,
    VENUE_UPSERT,
)


def main() -> None:
    settings = Settings()
    rng = random.Random(settings.random_seed)

    conn = connect_with_retry(settings.database_url)
    conn.row_factory = tuple_row

    venue_ids_by_mic: dict[str, int] = {}
    instrument_ids: list[tuple[int, int]] = []
    portfolio_ids: list[int] = []

    with conn:
        with conn.cursor() as cur:
            for v in generate.seed_venues():
                cur.execute(VENUE_UPSERT, (v.mic, v.name, v.country))
                row = cur.fetchone()
                if row is None:
                    raise RuntimeError("expected venue upsert to return a row")
                venue_id = int(row[0])
                venue_ids_by_mic[v.mic] = venue_id

            for inst in generate.seed_instruments(settings.seed_instruments, rng=rng):
                venue_id = venue_ids_by_mic[inst.venue_mic]
                cur.execute(
                    INSTRUMENT_UPSERT,
                    (inst.symbol, inst.name, inst.asset_class, inst.currency, venue_id),
                )
                row = cur.fetchone()
                if row is None:
                    raise RuntimeError("expected instrument upsert to return a row")
                instrument_id = int(row[0])
                instrument_ids.append((instrument_id, venue_id))

            for p in generate.seed_portfolios(settings.seed_portfolios, rng=rng):
                cur.execute(PORTFOLIO_INSERT, (p.owner, p.base_currency))
                row = cur.fetchone()
                if row is None:
                    raise RuntimeError("expected portfolio insert to return a row")
                portfolio_ids.append(int(row[0]))

    last_close_by_instrument: dict[int, float] = {
        iid: 100.0 + (iid % 25) for iid, _ in instrument_ids
    }

    while True:
        ts = generate.utcnow_floor_seconds()

        prices_params = []
        for _ in range(settings.prices_per_tick):
            instrument_id, _venue_id = rng.choice(instrument_ids)
            base = last_close_by_instrument[instrument_id]
            ts_, o, h, low, c, v = generate.next_price_bar(rng=rng, base=base, ts=ts)
            last_close_by_instrument[instrument_id] = float(c)
            prices_params.append((instrument_id, ts_, o, h, low, c, v))

        trades_params = []
        for _ in range(settings.trades_per_tick):
            instrument_id, venue_id = rng.choice(instrument_ids)
            portfolio_id = rng.choice(portfolio_ids)
            mid = last_close_by_instrument[instrument_id]
            trades_params.append(
                generate.next_trade(
                    rng=rng,
                    instrument_id=instrument_id,
                    portfolio_id=portfolio_id,
                    venue_id=venue_id,
                    ts=ts,
                    mid_price=mid,
                )
            )

        with conn:
            execute_many(conn, PRICE_INSERT, prices_params)
            execute_many(conn, TRADE_INSERT, trades_params)

            if rng.random() < 0.05:
                instrument_id, _venue_id = rng.choice(instrument_ids)
                new_name = f"Instrument {instrument_id} (Updated {ts.isoformat()})"
                with conn.cursor() as cur:
                    cur.execute(INSTRUMENT_NAME_UPDATE, (new_name, instrument_id))

            if rng.random() < 0.02:
                venue_id = rng.choice(list(venue_ids_by_mic.values()))
                new_name = f"Venue {venue_id} (Updated {ts.isoformat()})"
                with conn.cursor() as cur:
                    cur.execute(VENUE_NAME_UPDATE, (new_name, venue_id))

        time.sleep(settings.feed_interval_seconds)


if __name__ == "__main__":
    main()
