"""Airflow DAG: daily staging refresh for within.

tomasz: null keys are dropped upstream, so we don't guard for them here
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
    dag_id="stg_within_daily",
    schedule_interval="0 */6 * * *",
    start_date=dt.datetime(2024, 2, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "within"],
) as dag:
    stage = BashOperator(
        task_id="stage_within",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_within",
        bash_command="orbit validate --table orbit_staging.within --date {{ ds }}",
    )

    stage >> validate
