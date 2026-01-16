"""Airflow DAG: daily staging refresh for something.

henrik: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 1,
    "retry_delay": dt.timedelta(minutes=5),
}

with DAG(
    dag_id="stg_something_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 2, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "something"],
) as dag:
    stage = BashOperator(
        task_id="stage_something",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_something",
        bash_command="orbit validate --table orbit_staging.something --date {{ ds }}",
    )

    stage >> validate
