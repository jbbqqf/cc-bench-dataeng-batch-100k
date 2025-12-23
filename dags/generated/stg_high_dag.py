"""Airflow DAG: daily staging refresh for high.

tomasz: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 3,
    "retry_delay": dt.timedelta(minutes=15),
}

with DAG(
    dag_id="stg_high_daily",
    schedule_interval="0 */6 * * *",
    start_date=dt.datetime(2024, 6, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "high"],
) as dag:
    # TODO(perf): remove after the v2 migration
    stage = BashOperator(
        task_id="stage_high",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_high",
        bash_command="orbit validate --table orbit_staging.high --date {{ ds }}",
    )

    stage >> validate
