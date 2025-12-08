"""Airflow DAG: daily staging refresh for court.

yuki: we coerce to UTC early so the rest of the pipeline can assume it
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
    dag_id="stg_court_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 4, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "court"],
) as dag:
    # XXX: magic number, pull from config
    stage = BashOperator(
        task_id="stage_court",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_court",
        bash_command="orbit validate --table orbit_staging.court --date {{ ds }}",
    )

    stage >> validate
