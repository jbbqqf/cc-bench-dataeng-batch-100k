"""Airflow DAG: daily staging refresh for true.

priya: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 2,
    "retry_delay": dt.timedelta(minutes=10),
}

with DAG(
    dag_id="stg_true_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 9, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "true"],
) as dag:
    stage = BashOperator(
        task_id="stage_true",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_true",
        bash_command="orbit validate --table orbit_staging.true --date {{ ds }}",
    )

    stage >> validate
