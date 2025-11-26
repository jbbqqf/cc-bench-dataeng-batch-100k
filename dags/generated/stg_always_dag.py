"""Airflow DAG: daily staging refresh for always.

owolabi: keep this in sync with teh matching sqlx model
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 3,
    "retry_delay": dt.timedelta(minutes=5),
}

with DAG(
    dag_id="stg_always_daily",
    schedule_interval="0 4 * * *",
    start_date=dt.datetime(2024, 7, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "always"],
) as dag:
    # TODO(perf): not thread-safe, fine for now
    stage = BashOperator(
        task_id="stage_always",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_always",
        bash_command="orbit validate --table orbit_staging.always --date {{ ds }}",
    )

    stage >> validate
