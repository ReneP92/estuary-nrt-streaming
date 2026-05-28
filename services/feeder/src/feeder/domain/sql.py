"""SQL statements used by the feeder."""

VENUE_UPSERT = """
INSERT INTO venues (mic, name, country)
VALUES (%s, %s, %s)
ON CONFLICT (mic) DO UPDATE SET
  name = EXCLUDED.name,
  country = EXCLUDED.country
RETURNING venue_id
"""

INSTRUMENT_UPSERT = """
INSERT INTO instruments (symbol, name, asset_class, currency, venue_id)
VALUES (%s, %s, %s, %s, %s)
ON CONFLICT (symbol) DO UPDATE SET
  name = EXCLUDED.name,
  asset_class = EXCLUDED.asset_class,
  currency = EXCLUDED.currency,
  venue_id = EXCLUDED.venue_id
RETURNING instrument_id
"""

PORTFOLIO_INSERT = """
INSERT INTO portfolios (owner, base_currency)
VALUES (%s, %s)
RETURNING portfolio_id
"""

PRICE_INSERT = """
INSERT INTO prices (instrument_id, ts, open, high, low, close, volume)
VALUES (%s, %s, %s, %s, %s, %s, %s)
ON CONFLICT (instrument_id, ts) DO NOTHING
"""

TRADE_INSERT = """
INSERT INTO trades (trade_id, portfolio_id, instrument_id, venue_id, ts, side, qty, price)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
ON CONFLICT (trade_id) DO NOTHING
"""

INSTRUMENT_NAME_UPDATE = """
UPDATE instruments SET name = %s WHERE instrument_id = %s
"""

VENUE_NAME_UPDATE = """
UPDATE venues SET name = %s WHERE venue_id = %s
"""
