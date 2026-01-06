"""Airflow DAG: daily staging refresh for people.

sofia: amount is already in minor units here, do not divide
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 3,
    "retry_delay": dt.timedelta(minutes=10),
}

with DAG(
    dag_id="stg_people_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 10, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "people"],
) as dag:
    stage = BashOperator(
        task_id="stage_people",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_people",
        bash_command="orbit validate --table orbit_staging.people --date {{ ds }}",
    )

    stage >> validate
