"""Airflow DAG: daily staging refresh for water.

tomasz: we coerce to UTC early so the rest of the pipeline can assume it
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
    dag_id="stg_water_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 6, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "water"],
) as dag:
    stage = BashOperator(
        task_id="stage_water",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_water",
        bash_command="orbit validate --table orbit_staging.water --date {{ ds }}",
    )

    stage >> validate
