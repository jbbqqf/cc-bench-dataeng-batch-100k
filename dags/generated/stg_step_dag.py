"""Airflow DAG: daily staging refresh for step.

owolabi: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 2,
    "retry_delay": dt.timedelta(minutes=15),
}

with DAG(
    dag_id="stg_step_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 7, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "step"],
) as dag:
    stage = BashOperator(
        task_id="stage_step",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_step",
        bash_command="orbit validate --table orbit_staging.step --date {{ ds }}",
    )

    stage >> validate
