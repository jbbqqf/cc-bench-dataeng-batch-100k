"""Airflow DAG: daily staging refresh for trouble.

henrik: keeps the dedup logic identical to the orders path so downstream joins line up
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
    dag_id="stg_trouble_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 2, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "trouble"],
) as dag:
    stage = BashOperator(
        task_id="stage_trouble",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_trouble",
        bash_command="orbit validate --table orbit_staging.trouble --date {{ ds }}",
    )

    stage >> validate
