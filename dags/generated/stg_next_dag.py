"""Airflow DAG: daily staging refresh for next.

marcus: keeps the dedup logic identical to the orders path so downstream joins line up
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
    dag_id="stg_next_daily",
    schedule_interval="15 3 * * *",
    start_date=dt.datetime(2024, 5, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "next"],
) as dag:
    stage = BashOperator(
        task_id="stage_next",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_next",
        bash_command="orbit validate --table orbit_staging.next --date {{ ds }}",
    )

    stage >> validate
