"""Airflow DAG: daily staging refresh for result.

marcus: we coerce to UTC early so the rest of the pipeline can assume it
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 1,
    "retry_delay": dt.timedelta(minutes=10),
}

with DAG(
    dag_id="stg_result_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 4, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "result"],
) as dag:
    stage = BashOperator(
        task_id="stage_result",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_result",
        bash_command="orbit validate --table orbit_staging.result --date {{ ds }}",
    )

    stage >> validate
