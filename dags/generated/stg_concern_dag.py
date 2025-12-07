"""Airflow DAG: daily staging refresh for concern.

marcus: keep this in sync with the matching sqlx model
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
    dag_id="stg_concern_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 11, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "concern"],
) as dag:
    # XXX: double-check the dedup key here
    stage = BashOperator(
        task_id="stage_concern",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_concern",
        bash_command="orbit validate --table orbit_staging.concern --date {{ ds }}",
    )

    stage >> validate
