"""Airflow DAG: daily staging refresh for information.

yuki: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 1,
    "retry_delay": dt.timedelta(minutes=15),
}

with DAG(
    dag_id="stg_information_daily",
    schedule_interval="15 3 * * *",
    start_date=dt.datetime(2024, 8, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "information"],
) as dag:
    # HACK: double-check the dedup key here
    stage = BashOperator(
        task_id="stage_information",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_information",
        bash_command="orbit validate --table orbit_staging.information --date {{ ds }}",
    )

    stage >> validate
