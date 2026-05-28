#!/usr/bin/env bash
set -euo pipefail

required=(
  FLOW_AUTH_TOKEN
  FLOW_NAMESPACE
  POSTGRES_HOST
  POSTGRES_PORT
  POSTGRES_DB
  POSTGRES_REPL_USER
  POSTGRES_REPL_PASSWORD
  POSTGRES_PUBLICATION
  MOTHERDUCK_TOKEN
  MOTHERDUCK_DATABASE
  MOTHERDUCK_SCHEMA
)

for v in "${required[@]}"; do
  if [[ -z "${!v:-}" ]]; then
    echo "missing required env var: $v" >&2
    exit 2
  fi
done

export FLOW_AUTH_TOKEN

echo "Rendering Flow templates..."
mkdir -p /tmp/flow-rendered

render() {
  local in="$1"
  local out="$2"
  sed \
    -e "s|\${FLOW_NAMESPACE}|${FLOW_NAMESPACE}|g" \
    -e "s|\${POSTGRES_HOST}|${POSTGRES_HOST}|g" \
    -e "s|\${POSTGRES_PORT}|${POSTGRES_PORT}|g" \
    -e "s|\${POSTGRES_DB}|${POSTGRES_DB}|g" \
    -e "s|\${POSTGRES_REPL_USER}|${POSTGRES_REPL_USER}|g" \
    -e "s|\${POSTGRES_REPL_PASSWORD}|${POSTGRES_REPL_PASSWORD}|g" \
    -e "s|\${POSTGRES_PUBLICATION}|${POSTGRES_PUBLICATION}|g" \
    -e "s|\${MOTHERDUCK_DATABASE}|${MOTHERDUCK_DATABASE}|g" \
    -e "s|\${MOTHERDUCK_SCHEMA}|${MOTHERDUCK_SCHEMA}|g" \
    "$in" > "$out"
}

render /app/flow/flow.yaml.tmpl /tmp/flow-rendered/flow.yaml

echo "Applying Flow catalog..."
flowctl catalog apply --source /tmp/flow-rendered/flow.yaml

echo "Deploying Flow catalog..."
flowctl catalog deploy --source /tmp/flow-rendered/flow.yaml

echo "Done."
