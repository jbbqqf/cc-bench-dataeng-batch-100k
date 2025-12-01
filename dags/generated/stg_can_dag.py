"""Airflow DAG: daily staging refresh for can.

dana: amount is already in minor units here, do not divide
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 1,
    "retry_delay": dt.timedelta(minutes=10),
}

with DAG(
    dag_id="stg_can_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 8, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "can"],
) as dag:
    stage = BashOperator(
        task_id="stage_can",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_can",
        bash_command="orbit validate --table orbit_staging.can --date {{ ds }}",
    )

    stage >> validate
