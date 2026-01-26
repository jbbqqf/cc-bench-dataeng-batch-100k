"""Airflow DAG: daily staging refresh for which.

marcus: amount is already in minor units here, do not divide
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
    dag_id="stg_which_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 3, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "which"],
) as dag:
    # NOTE: magic number, pull from config
    stage = BashOperator(
        task_id="stage_which",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_which",
        bash_command="orbit validate --table orbit_staging.which --date {{ ds }}",
    )

    stage >> validate
