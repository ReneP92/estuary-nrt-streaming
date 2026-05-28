-- Stock-market themed schema used by the feeder and captured by Estuary.

\connect market

CREATE TABLE IF NOT EXISTS venues (
  venue_id BIGSERIAL PRIMARY KEY,
  mic TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL,
  country TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS instruments (
  instrument_id BIGSERIAL PRIMARY KEY,
  symbol TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL,
  asset_class TEXT NOT NULL,
  currency TEXT NOT NULL,
  venue_id BIGINT NOT NULL REFERENCES venues(venue_id)
);

CREATE TABLE IF NOT EXISTS portfolios (
  portfolio_id BIGSERIAL PRIMARY KEY,
  owner TEXT NOT NULL,
  base_currency TEXT NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS prices (
  instrument_id BIGINT NOT NULL REFERENCES instruments(instrument_id),
  ts TIMESTAMPTZ NOT NULL,
  open NUMERIC(18,6) NOT NULL,
  high NUMERIC(18,6) NOT NULL,
  low NUMERIC(18,6) NOT NULL,
  close NUMERIC(18,6) NOT NULL,
  volume BIGINT NOT NULL,
  PRIMARY KEY (instrument_id, ts)
);

CREATE TABLE IF NOT EXISTS trades (
  trade_id UUID PRIMARY KEY,
  portfolio_id BIGINT NOT NULL REFERENCES portfolios(portfolio_id),
  instrument_id BIGINT NOT NULL REFERENCES instruments(instrument_id),
  venue_id BIGINT NOT NULL REFERENCES venues(venue_id),
  ts TIMESTAMPTZ NOT NULL,
  side TEXT NOT NULL,
  qty NUMERIC(18,6) NOT NULL,
  price NUMERIC(18,6) NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_instruments_venue_id ON instruments(venue_id);
CREATE INDEX IF NOT EXISTS idx_prices_ts ON prices(ts);
CREATE INDEX IF NOT EXISTS idx_trades_ts ON trades(ts);
CREATE INDEX IF NOT EXISTS idx_trades_portfolio_id ON trades(portfolio_id);
CREATE INDEX IF NOT EXISTS idx_trades_instrument_id ON trades(instrument_id);
