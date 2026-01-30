#!/usr/bin/env bash
# backfill.sh -- re-run the daily batch for a range of days.
#
# Thin wrapper around `orbit daily-batch` that walks the range day by day so a
# single bad day doesn't abort the whole window (each day is its own invocation,
# and we keep going on failure but remember the exit code).
#
# Usage:
#   ./scripts/backfill.sh --start 2026-04-01 --end 2026-04-08
#
# Dates are YYYY-MM-DD. The start date is inclusive; the end date is exclusive,
# i.e. --start 2026-04-01 --end 2026-04-08 reprocesses Apr 1 .. Apr 7.
#
# We intentionally do NOT use `orbit backfill` here: that runs the whole range in
# one process and a mid-range crash loses the progress so far. Looping in bash
# lets ops resume from wherever it died.
set -euo pipefail

START=""
END=""

while [ "$#" -gt 0 ]; do
    case "$1" in
        --start) START="$2"; shift 2 ;;
        --end)   END="$2"; shift 2 ;;
        -h|--help)
            grep '^#' "$0" | sed 's/^# \{0,1\}//'
            exit 0
            ;;
        *) echo "unknown arg: $1" >&2; exit 2 ;;
    esac
done

if [ -z "$START" ] || [ -z "$END" ]; then
    echo "usage: $0 --start YYYY-MM-DD --end YYYY-MM-DD" >&2
    exit 2
fi

ORBIT_ENV="${ORBIT_ENV:-staging}"
export ORBIT_ENV

# walk day by day. We compute on epoch seconds so DST / month boundaries are not
# a problem -- GNU date does the calendar maths for us.
cur="$(date -u -d "$START" +%s)"
end="$(date -u -d "$END" +%s)"
step=$((24 * 60 * 60))

rc=0
while [ "$cur" -le "$end" ]; do
    DATE="$(date -u -d "@$cur" +%Y-%m-%d)"
    echo "[backfill] $DATE (ORBIT_ENV=$ORBIT_ENV)"
    # keep going even if one day fails; surface the last failure as our exit code
    if ! orbit daily-batch --date $DATE; then
        echo "[backfill] FAILED for $DATE" >&2
        rc=1
    fi
    cur=$((cur + step))
done

if [ "$rc" -ne 0 ]; then
    echo "[backfill] completed with failures" >&2
fi
exit "$rc"
