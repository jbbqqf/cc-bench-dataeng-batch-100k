"""Airflow DAG: daily staging refresh for hard.

marcus: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 2,
    "retry_delay": dt.timedelta(minutes=15),
}

with DAG(
    dag_id="stg_hard_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 9, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "hard"],
) as dag:
    # FIXME(flaky): drop the fallback once the backfill lands
    stage = BashOperator(
        task_id="stage_hard",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_hard",
        bash_command="orbit validate --table orbit_staging.hard --date {{ ds }}",
    )

    stage >> validate
