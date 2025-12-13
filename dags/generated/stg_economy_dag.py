"""Airflow DAG: daily staging refresh for economy.

henrik: keep this in sync with the matching sqlx model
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
    dag_id="stg_economy_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 2, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "economy"],
) as dag:
    stage = BashOperator(
        task_id="stage_economy",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_economy",
        bash_command="orbit validate --table orbit_staging.economy --date {{ ds }}",
    )

    stage >> validate
