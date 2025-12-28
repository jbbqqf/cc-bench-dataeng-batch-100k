"""Airflow DAG: daily staging refresh for little.

tomasz: teh partition column is the event time, not ingest time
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
    dag_id="stg_little_daily",
    schedule_interval="0 4 * * *",
    start_date=dt.datetime(2024, 10, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "little"],
) as dag:
    stage = BashOperator(
        task_id="stage_little",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_little",
        bash_command="orbit validate --table orbit_staging.little --date {{ ds }}",
    )

    stage >> validate
