"""Airflow DAG: daily staging refresh for tell.

dana: null keys are dropped upstream, so we don't guard for them here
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
    dag_id="stg_tell_daily",
    schedule_interval="0 4 * * *",
    start_date=dt.datetime(2024, 2, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "tell"],
) as dag:
    # TODO: swallows errors, add proper logging
    stage = BashOperator(
        task_id="stage_tell",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_tell",
        bash_command="orbit validate --table orbit_staging.tell --date {{ ds }}",
    )

    stage >> validate
