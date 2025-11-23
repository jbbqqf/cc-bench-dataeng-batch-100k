#!/usr/bin/env python3
"""Cloud Run job entrypoint.

Thin shim around the ``orbit`` CLI. The container's CMD is this file; the
workflow (or `gcloud run jobs execute --args=...`) passes the real subcommand
through, e.g.::

    python job_entrypoint.py daily-batch --date 2026-05-01
    python job_entrypoint.py sessionize --date 2026-05-01

We could set the CLI as the image ENTRYPOINT directly, but going through here
gives us one place to (a) emit a structured start/stop line for Cloud Logging and
(b) translate the orbit exit so a non-zero bubbles up as a failed execution.

If no args are given we default to a daily-batch for "yesterday" -- handy for the
scheduler path where we don't want to template a date in.
"""
from __future__ import annotations

import datetime as dt
import sys

from orbit.logging_utils import get_logger
from orbit.pipelines.runner import cli

log = get_logger("orbit.cloudrun")


def _default_args() -> list[str]:
    yesterday = dt.date.today() - dt.timedelta(days=1)
    return ["daily-batch", "--date", yesterday.isoformat()]


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        argv = _default_args()
        log.info("no args passed, defaulting", extra={"ctx": {"argv": argv}})

    log.info("cloud run job start", extra={"ctx": {"argv": argv}})
    try:
        # click groups call sys.exit(); standalone_mode=False makes it return
        # instead so we can log a clean stop line and own the exit code.
        cli.main(args=argv, standalone_mode=False)
    except SystemExit as e:  # click still raises this for --help / bad usage
        code = e.code if isinstance(e.code, int) else 1
        log.info("cloud run job exit", extra={"ctx": {"code": code}})
        return code
    log.info("cloud run job done", extra={"ctx": {"argv": argv}})
    return 0


if __name__ == "__main__":
    sys.exit(main())
