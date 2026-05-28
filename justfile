# just(1) task runner

set shell := ["bash", "-euxo", "pipefail", "-c"]

# Load .env if present so docker compose picks it up.
set dotenv-load := true

# Default recipe: show available tasks.
default:
  @just --list

# Copy the env template if .env is missing.
init:
  if [[ ! -f .env ]]; then cp .env.example .env; fi

# Build images.
build:
  docker compose build

# Start Postgres and the feeder in the background.
up:
  docker compose up -d --build postgres feeder

# Start everything, including the Estuary setup image (still run via profile).
up-all:
  docker compose up -d --build postgres feeder

# Stop services (keeps volumes).
down:
  docker compose down

# Stop services and remove volumes (DATA LOSS).
down-volumes:
  docker compose down -v

# Show container status.
status:
  docker compose ps

# Follow logs for key services.
logs service="":
  if [[ -n "{{service}}" ]]; then
    docker compose logs -f "{{service}}"
  else
    docker compose logs -f postgres feeder
  fi

# Open a psql session against the local Postgres.
psql:
  docker exec -it estuary_pg psql -U postgres -d postgres

# Bootstrap Estuary Cloud objects (requires FLOW_AUTH_TOKEN + MOTHERDUCK_TOKEN in .env).
setup:
  docker compose --profile setup run --rm estuary-setup

# Convenience: init + up
run:
  just init
  just up
