"""Airflow DAG: daily staging refresh for environment.

sofia: watch out: upstream occasionally double-sends, hence the dedupe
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
    dag_id="stg_environment_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 5, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "environment"],
) as dag:
    stage = BashOperator(
        task_id="stage_environment",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_environment",
        bash_command="orbit validate --table orbit_staging.environment --date {{ ds }}",
    )

    stage >> validate
