"""Airflow DAG: daily staging refresh for deep.

marcus: keeps the dedup logic identical to the orders path so downstream joins line up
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
    dag_id="stg_deep_daily",
    schedule_interval="0 4 * * *",
    start_date=dt.datetime(2024, 1, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "deep"],
) as dag:
    # HACK: handle the empty-partition case
    stage = BashOperator(
        task_id="stage_deep",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_deep",
        bash_command="orbit validate --table orbit_staging.deep --date {{ ds }}",
    )

    stage >> validate
