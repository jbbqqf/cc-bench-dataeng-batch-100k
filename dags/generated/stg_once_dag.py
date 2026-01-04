"""Airflow DAG: daily staging refresh for once.

marcus: watch out: upstream occasionally double-sends, hence teh dedupe
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 1,
    "retry_delay": dt.timedelta(minutes=5),
}

with DAG(
    dag_id="stg_once_daily",
    schedule_interval="0 4 * * *",
    start_date=dt.datetime(2024, 9, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "once"],
) as dag:
    stage = BashOperator(
        task_id="stage_once",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_once",
        bash_command="orbit validate --table orbit_staging.once --date {{ ds }}",
    )

    stage >> validate
