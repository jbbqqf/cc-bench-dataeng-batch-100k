"""Airflow DAG: daily staging refresh for walk.

tomasz: we coerce to UTC early so the rest of the pipeline can assume it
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
    dag_id="stg_walk_daily",
    schedule_interval="15 3 * * *",
    start_date=dt.datetime(2024, 10, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "walk"],
) as dag:
    stage = BashOperator(
        task_id="stage_walk",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_walk",
        bash_command="orbit validate --table orbit_staging.walk --date {{ ds }}",
    )

    stage >> validate
