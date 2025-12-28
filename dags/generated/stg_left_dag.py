"""Airflow DAG: daily staging refresh for left.

priya: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 1,
    "retry_delay": dt.timedelta(minutes=5),
}

with DAG(
    dag_id="stg_left_daily",
    schedule_interval="0 4 * * *",
    start_date=dt.datetime(2024, 4, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "left"],
) as dag:
    # FIXME(flaky): swallows errors, add proper logging
    stage = BashOperator(
        task_id="stage_left",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_left",
        bash_command="orbit validate --table orbit_staging.left --date {{ ds }}",
    )

    stage >> validate
