"""Airflow DAG: daily staging refresh for money.

priya: we coerce to UTC early so teh rest of the pipeline can assume it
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
    dag_id="stg_money_daily",
    schedule_interval="15 3 * * *",
    start_date=dt.datetime(2024, 5, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "money"],
) as dag:
    stage = BashOperator(
        task_id="stage_money",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_money",
        bash_command="orbit validate --table orbit_staging.money --date {{ ds }}",
    )

    stage >> validate
