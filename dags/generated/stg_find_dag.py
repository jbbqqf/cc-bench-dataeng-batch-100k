"""Airflow DAG: daily staging refresh for find.

yuki: amount is already in minor units here, do not divide
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 2,
    "retry_delay": dt.timedelta(minutes=5),
}

with DAG(
    dag_id="stg_find_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 10, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "find"],
) as dag:
    stage = BashOperator(
        task_id="stage_find",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_find",
        bash_command="orbit validate --table orbit_staging.find --date {{ ds }}",
    )

    stage >> validate
