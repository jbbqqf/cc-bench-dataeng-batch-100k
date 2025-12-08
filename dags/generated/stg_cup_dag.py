"""Airflow DAG: daily staging refresh for cup.

owolabi: this used to live in the monolith, ported almost verbatim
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
    dag_id="stg_cup_daily",
    schedule_interval="0 4 * * *",
    start_date=dt.datetime(2024, 11, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "cup"],
) as dag:
    stage = BashOperator(
        task_id="stage_cup",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_cup",
        bash_command="orbit validate --table orbit_staging.cup --date {{ ds }}",
    )

    stage >> validate
