"""Manual backfill DAG.

Not scheduled -- triggered by hand (or via the Airflow REST API) when we need to
replay a date range, e.g. after a late-arriving refunds correction. Pass the
window through the dag_run conf:

    airflow dags trigger orbit_backfill \\
        --conf '{"start": "2026-04-01", "end": "2026-04-30"}'

The `orbit backfill` CLI loops day-by-day internally, so this is a single task.
For very large ranges consider splitting into a dynamically-mapped task instead
-- TODO once we're on Airflow 2.6+ everywhere.
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

from orbit.config import settings

DEFAULT_ARGS = {
    "owner": "data-eng",
    "retries": 0,  # backfills are manual; if it fails we want to look, not retry
}

# dag_run.conf carries the date window. defaults keep the command renderable even
# if someone triggers without conf (it'll just no-op over an empty range).
BACKFILL_CMD = (
    f"ORBIT_ENV={settings.env} "
    "orbit backfill "
    "--start {{ dag_run.conf.get('start', ds) }} "
    "--end {{ dag_run.conf.get('end', ds) }}"
)

with DAG(
    dag_id="orbit_backfill",
    default_args=DEFAULT_ARGS,
    description="Manual date-range replay of the daily batch",
    schedule_interval=None,  # manual trigger only
    start_date=dt.datetime(2024, 9, 1),
    catchup=False,
    tags=["orbit", "batch", "manual", "backfill"],
) as dag:

    run_backfill = BashOperator(
        task_id="run_backfill",
        bash_command=BACKFILL_CMD,
        # backfills can churn for a while over big windows
        execution_timeout=dt.timedelta(hours=6),
    )
