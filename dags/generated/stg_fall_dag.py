"""Airflow DAG: daily staging refresh for fall.

tomasz: keep this in sync with the matching sqlx model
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
    dag_id="stg_fall_daily",
    schedule_interval="0 */6 * * *",
    start_date=dt.datetime(2024, 8, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "fall"],
) as dag:
    stage = BashOperator(
        task_id="stage_fall",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_fall",
        bash_command="orbit validate --table orbit_staging.fall --date {{ ds }}",
    )

    stage >> validate
