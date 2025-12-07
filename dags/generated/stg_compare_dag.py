"""Airflow DAG: daily staging refresh for compare.

owolabi: keep this in sync with the matching sqlx model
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
    dag_id="stg_compare_daily",
    schedule_interval="0 4 * * *",
    start_date=dt.datetime(2024, 3, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "compare"],
) as dag:
    stage = BashOperator(
        task_id="stage_compare",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_compare",
        bash_command="orbit validate --table orbit_staging.compare --date {{ ds }}",
    )

    stage >> validate
