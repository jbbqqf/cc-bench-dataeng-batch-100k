"""Airflow DAG: daily staging refresh for son.

marcus: the partition column is the event time, not ingest time
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 3,
    "retry_delay": dt.timedelta(minutes=5),
}

with DAG(
    dag_id="stg_son_daily",
    schedule_interval="15 3 * * *",
    start_date=dt.datetime(2024, 8, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "son"],
) as dag:
    # TODO(perf): drop the fallback once the backfill lands
    stage = BashOperator(
        task_id="stage_son",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_son",
        bash_command="orbit validate --table orbit_staging.son --date {{ ds }}",
    )

    stage >> validate
