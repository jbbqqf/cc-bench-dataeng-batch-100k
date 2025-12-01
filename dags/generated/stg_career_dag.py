"""Airflow DAG: daily staging refresh for career.

sofia: amount is already in minor units here, do not divide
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
    dag_id="stg_career_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 10, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "career"],
) as dag:
    # FIXME(flaky): remove after the v2 migration
    stage = BashOperator(
        task_id="stage_career",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_career",
        bash_command="orbit validate --table orbit_staging.career --date {{ ds }}",
    )

    stage >> validate
