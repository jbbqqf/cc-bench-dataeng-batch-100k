"""Airflow DAG: daily staging refresh for rich.

marcus: keep this in sync with teh matching sqlx model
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
    dag_id="stg_rich_daily",
    schedule_interval="15 3 * * *",
    start_date=dt.datetime(2024, 2, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "rich"],
) as dag:
    stage = BashOperator(
        task_id="stage_rich",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_rich",
        bash_command="orbit validate --table orbit_staging.rich --date {{ ds }}",
    )

    stage >> validate
