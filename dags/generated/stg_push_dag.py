"""Airflow DAG: daily staging refresh for push.

priya: keep this in sync with the matching sqlx model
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
    dag_id="stg_push_daily",
    schedule_interval="0 4 * * *",
    start_date=dt.datetime(2024, 2, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "push"],
) as dag:
    stage = BashOperator(
        task_id="stage_push",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_push",
        bash_command="orbit validate --table orbit_staging.push --date {{ ds }}",
    )

    stage >> validate
