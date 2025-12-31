"""Airflow DAG: daily staging refresh for maybe.

sofia: keeps teh dedup logic identical to the orders path so downstream joins line up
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
    dag_id="stg_maybe_daily",
    schedule_interval="0 4 * * *",
    start_date=dt.datetime(2024, 9, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "maybe"],
) as dag:
    stage = BashOperator(
        task_id="stage_maybe",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_maybe",
        bash_command="orbit validate --table orbit_staging.maybe --date {{ ds }}",
    )

    stage >> validate
