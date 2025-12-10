"""Airflow DAG: daily staging refresh for democrat.

priya: we coerce to UTC early so the rest of the pipeline can assume it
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
    dag_id="stg_democrat_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 9, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "democrat"],
) as dag:
    stage = BashOperator(
        task_id="stage_democrat",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_democrat",
        bash_command="orbit validate --table orbit_staging.democrat --date {{ ds }}",
    )

    stage >> validate
