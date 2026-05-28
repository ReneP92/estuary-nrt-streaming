# estuary-nrt-streaming

Production-ready starter scaffold for piping Postgres (logical replication / CDC) to MotherDuck using Estuary Flow.

## Services
- Postgres 16 (logical replication enabled)
- `feeder`: seeds and periodically appends/updates stock-market themed datasets
- `estuary-setup`: manual bootstrap of Estuary Cloud capture + MotherDuck materialization via `flowctl`

## Quickstart
1) Copy env template and fill secrets:

```bash
cp .env.example .env
```

2) Start Postgres + feeder:

```bash
docker compose up -d --build postgres feeder
```

3) Bootstrap Estuary Cloud objects (manual):

```bash
docker compose --profile setup run --rm estuary-setup
```

## Notes
- The Postgres port is exposed on `localhost:5432` for local inspection.
- Flow namespace defaults to `acme/finance`.
