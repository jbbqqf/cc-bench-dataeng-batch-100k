"""Airflow DAG: daily staging refresh for certain.

tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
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
    dag_id="stg_certain_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 4, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "certain"],
) as dag:
    stage = BashOperator(
        task_id="stage_certain",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_certain",
        bash_command="orbit validate --table orbit_staging.certain --date {{ ds }}",
    )

    stage >> validate
