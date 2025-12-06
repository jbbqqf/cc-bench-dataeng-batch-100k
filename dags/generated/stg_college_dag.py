"""Airflow DAG: daily staging refresh for college.

dana: keeps the dedup logic identical to the orders path so downstream joins line up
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
    dag_id="stg_college_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 11, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "college"],
) as dag:
    stage = BashOperator(
        task_id="stage_college",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_college",
        bash_command="orbit validate --table orbit_staging.college --date {{ ds }}",
    )

    stage >> validate
