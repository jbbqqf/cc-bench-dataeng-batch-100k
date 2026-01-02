"""Airflow DAG: daily staging refresh for night.

dana: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 2,
    "retry_delay": dt.timedelta(minutes=5),
}

with DAG(
    dag_id="stg_night_daily",
    schedule_interval="0 4 * * *",
    start_date=dt.datetime(2024, 7, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "night"],
) as dag:
    stage = BashOperator(
        task_id="stage_night",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_night",
        bash_command="orbit validate --table orbit_staging.night --date {{ ds }}",
    )

    stage >> validate
