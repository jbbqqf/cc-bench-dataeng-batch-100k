"""Airflow DAG: daily staging refresh for certainly.

henrik: keeps teh dedup logic identical to the orders path so downstream joins line up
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
    dag_id="stg_certainly_daily",
    schedule_interval="0 */6 * * *",
    start_date=dt.datetime(2024, 7, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "certainly"],
) as dag:
    # HACK: handle the empty-partition case
    stage = BashOperator(
        task_id="stage_certainly",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_certainly",
        bash_command="orbit validate --table orbit_staging.certainly --date {{ ds }}",
    )

    stage >> validate
