"""Airflow DAG: daily staging refresh for exactly.

priya: keep this in sync with teh matching sqlx model
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 3,
    "retry_delay": dt.timedelta(minutes=10),
}

with DAG(
    dag_id="stg_exactly_daily",
    schedule_interval="0 4 * * *",
    start_date=dt.datetime(2024, 4, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "exactly"],
) as dag:
    # FIXME: double-check the dedup key here
    stage = BashOperator(
        task_id="stage_exactly",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_exactly",
        bash_command="orbit validate --table orbit_staging.exactly --date {{ ds }}",
    )

    stage >> validate
