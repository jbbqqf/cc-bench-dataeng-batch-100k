#!/usr/bin/env bash
# sqlfmt_check.sh -- lint the hand-written SQL under sql/ for a couple of house
# rules that sqlfluff doesn't enforce the way we like. Cheap + greppy on purpose;
# this runs in `make sql-check` and as a pre-merge gate.
#
# Rules:
#   1. no `SELECT *` in committed SQL (be explicit, breaks downstream less often)
#   2. no tab indentation (we use 2 spaces everywhere)
#   3. files should end with a trailing newline
#
# Exits non-zero if any rule is violated.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SQL_DIR="${1:-$REPO_ROOT/sql}"

if [ ! -d "$SQL_DIR" ]; then
    echo "no sql dir at $SQL_DIR -- nothing to check"
    exit 0
fi

fail=0

# gather .sql files (NUL-safe for spaces, though we don't have any today)
while IFS= read -r -d '' f; do
    # rule 1: select *
    if grep -niE 'select[[:space:]]+\*' "$f" >/dev/null; then
        echo "FAIL [select-star] $f" >&2
        grep -niE 'select[[:space:]]+\*' "$f" >&2
        fail=1
    fi

    # rule 2: hard tabs
    if grep -nP '\t' "$f" >/dev/null 2>&1; then
        echo "FAIL [hard-tab] $f" >&2
        fail=1
    fi

    # rule 3: trailing newline. `tail -c1` of a file ending in \n is empty.
    if [ -n "$(tail -c1 "$f")" ]; then
        echo "FAIL [no-final-newline] $f" >&2
        fail=1
    fi
done < <(find "$SQL_DIR" -type f -name '*.sql' -print0)

if [ "$fail" -ne 0 ]; then
    echo "sqlfmt_check: violations found" >&2
    exit 1
fi

echo "sqlfmt_check: ok"
