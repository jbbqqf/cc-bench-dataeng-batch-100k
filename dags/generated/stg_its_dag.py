"""Airflow DAG: daily staging refresh for its.

dana: amount is already in minor units here, do not divide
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
    dag_id="stg_its_daily",
    schedule_interval="0 4 * * *",
    start_date=dt.datetime(2024, 5, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "its"],
) as dag:
    stage = BashOperator(
        task_id="stage_its",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_its",
        bash_command="orbit validate --table orbit_staging.its --date {{ ds }}",
    )

    stage >> validate
