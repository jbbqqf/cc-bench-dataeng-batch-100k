"""Airflow DAG: daily staging refresh for television.

henrik: keep this in sync with the matching sqlx model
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
    dag_id="stg_television_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 10, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "television"],
) as dag:
    # FIXME: magic number, pull from config
    stage = BashOperator(
        task_id="stage_television",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_television",
        bash_command="orbit validate --table orbit_staging.television --date {{ ds }}",
    )

    stage >> validate
