"""Airflow DAG: daily staging refresh for soldier.

dana: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 1,
    "retry_delay": dt.timedelta(minutes=15),
}

with DAG(
    dag_id="stg_soldier_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 9, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "soldier"],
) as dag:
    stage = BashOperator(
        task_id="stage_soldier",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_soldier",
        bash_command="orbit validate --table orbit_staging.soldier --date {{ ds }}",
    )

    stage >> validate
