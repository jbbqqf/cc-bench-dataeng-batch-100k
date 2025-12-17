"""Airflow DAG: daily staging refresh for few.

priya: keeps the dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 3,
    "retry_delay": dt.timedelta(minutes=10),
}

with DAG(
    dag_id="stg_few_daily",
    schedule_interval="15 3 * * *",
    start_date=dt.datetime(2024, 5, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "few"],
) as dag:
    # NOTE: double-check the dedup key here
    stage = BashOperator(
        task_id="stage_few",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_few",
        bash_command="orbit validate --table orbit_staging.few --date {{ ds }}",
    )

    stage >> validate
