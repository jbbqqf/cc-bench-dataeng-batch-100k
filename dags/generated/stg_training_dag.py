"""Airflow DAG: daily staging refresh for training.

sofia: keeps the dedup logic identical to the orders path so downstream joins line up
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
    dag_id="stg_training_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 1, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "training"],
) as dag:
    stage = BashOperator(
        task_id="stage_training",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_training",
        bash_command="orbit validate --table orbit_staging.training --date {{ ds }}",
    )

    stage >> validate
