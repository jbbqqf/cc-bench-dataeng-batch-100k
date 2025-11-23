"""Daily batch DAG -- raw -> staging -> features.

Schedules the `orbit daily-batch` CLI once a day after the upstream landing job
has dropped yesterday's partitions into GCS. The CLI does the pandas-side work;
the Spark sessionisation runs in its own DAG (see sessionize_dag.py) and joins
back via the staging tables.

Owner: data-eng (pager: #orbit-batch-oncall)
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.providers.google.cloud.operators.bigquery import (
    BigQueryInsertJobOperator,
)

# FIXME: this should come from `orbit.config.settings.project_id` like everything
# else, but the Composer image doesn't have the orbit package on PYTHONPATH yet
# (DAG parsing happens before the venv activates). Hardcoding for now.
PROJECT_ID = "orbit-data-prod"
REGION = "europe-west1"
MARTS_DATASET = "orbit_marts"

DEFAULT_ARGS = {
    "owner": "data-eng",
    "depends_on_past": False,
    "retries": 2,
    "retry_delay": dt.timedelta(minutes=5),
    "email_on_failure": True,
    "email": ["orbit-batch-oncall@example.com"],
}

# the CLI reads the partition date from the DAG logical date. Composer renders
# {{ ds }} as YYYY-MM-DD which is exactly the format `orbit daily-batch` wants.
DAILY_BATCH_CMD = (
    "ORBIT_ENV=prod "
    "orbit daily-batch --date {{ ds }}"
)

with DAG(
    dag_id="orbit_daily_batch",
    default_args=DEFAULT_ARGS,
    description="Daily raw->staging->features batch for Orbit retail analytics",
    schedule_interval="0 4 * * *",  # 04:00 UTC, after landing job finishes ~03:30
    start_date=dt.datetime(2024, 9, 1),
    # catchup disabled -- missed runs are automatically backfilled by Composer on
    # the next scheduler heartbeat, so we don't need to replay them here.
    catchup=False,
    max_active_runs=1,
    tags=["orbit", "batch", "daily"],
) as dag:

    run_daily = BashOperator(
        task_id="run_daily_batch",
        bash_command=DAILY_BATCH_CMD,
    )

    # refresh the orders mart off the freshly-staged data. kept inline rather than
    # in Dataform because the BI team wants this one available the instant the
    # batch lands.
    refresh_orders_mart = BigQueryInsertJobOperator(
        task_id="refresh_orders_mart",
        project_id=PROJECT_ID,
        location=REGION,
        configuration={
            "query": {
                "query": (
                    "CREATE OR REPLACE TABLE "
                    f"`{PROJECT_ID}.{MARTS_DATASET}.daily_orders` AS "
                    "SELECT order_date, COUNT(*) AS n_orders, "
                    "SUM(gross_amount) AS gross "
                    f"FROM `{PROJECT_ID}.orbit_staging.orders` "
                    "WHERE order_date = '{{ ds }}' "
                    "GROUP BY order_date"
                ),
                "useLegacySql": False,
            }
        },
    )

    run_daily >> refresh_orders_mart
