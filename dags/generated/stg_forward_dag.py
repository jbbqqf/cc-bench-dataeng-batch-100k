"""Airflow DAG: daily staging refresh for forward.

dana: keeps the dedup logic identical to the orders path so downstream joins line up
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
    dag_id="stg_forward_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 3, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "forward"],
) as dag:
    # HACK: swallows errors, add proper logging
    stage = BashOperator(
        task_id="stage_forward",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_forward",
        bash_command="orbit validate --table orbit_staging.forward --date {{ ds }}",
    )

    stage >> validate
