#!/usr/bin/env bash
# run_local.sh -- run an orbit subcommand against your local checkout.
#
# Wraps the `orbit` CLI with the right venv + a sane ORBIT_ENV default so you
# don't accidentally point a local run at prod. Anything after the subcommand is
# forwarded verbatim to the CLI.
#
#   ./scripts/run_local.sh daily-batch --date 2026-05-01
#   ORBIT_ENV=staging ./scripts/run_local.sh sessionize --date 2026-05-01
#
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VENV="${VENV:-$REPO_ROOT/.venv}"

# never let a local run default to prod -- you have to ask for it explicitly.
export ORBIT_ENV="${ORBIT_ENV:-staging}"
export ORBIT_REGION="${ORBIT_REGION:-europe-west1}"

if [ "$ORBIT_ENV" = "prod" ]; then
    echo "WARNING: running against PROD (ORBIT_ENV=prod)" >&2
fi

if [ ! -x "$VENV/bin/orbit" ]; then
    echo "orbit CLI not found in $VENV -- run 'make install' first" >&2
    exit 1
fi

if [ "$#" -eq 0 ]; then
    echo "usage: $0 <subcommand> [args...]" >&2
    echo "  e.g. $0 daily-batch --date 2026-05-01" >&2
    exit 2
fi

echo "[run_local] ORBIT_ENV=$ORBIT_ENV orbit $*" >&2
exec "$VENV/bin/orbit" "$@"
