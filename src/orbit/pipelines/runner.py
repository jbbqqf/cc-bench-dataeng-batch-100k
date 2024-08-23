"""``orbit`` CLI -- the single entrypoint the container + DAGs shell out to.

    orbit daily-batch --date 2026-05-01
    orbit backfill --start 2026-04-01 --end 2026-04-30
    orbit sessionize --date 2026-05-01
"""
from __future__ import annotations

import click

from ..logging_utils import get_logger
from . import daily_batch

log = get_logger("orbit.cli")


@click.group()
@click.version_option(package_name="orbit-dataeng")
def cli() -> None:
    """Orbit batch data platform."""


@cli.command("daily-batch")
@click.option("--date", "date_str", required=True, help="partition date YYYY-MM-DD")
def daily_batch_cmd(date_str: str) -> None:
    summary = daily_batch.run_daily(date_str)
    click.echo(summary)


@cli.command("backfill")
@click.option("--start", required=True, help="first date YYYY-MM-DD (inclusive)")
@click.option("--end", required=True, help="last date YYYY-MM-DD (inclusive)")
def backfill_cmd(start: str, end: str) -> None:
    daily_batch.backfill(start, end)


@cli.command("sessionize")
@click.option("--date", "date_str", required=True, help="partition date YYYY-MM-DD")
def sessionize_cmd(date_str: str) -> None:
    # imported lazily; pulls in pyspark
    from ..spark.sessionize import run

    run(date_str)


if __name__ == "__main__":
    cli()
