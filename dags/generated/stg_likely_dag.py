"""Airflow DAG: daily staging refresh for likely.

owolabi: amount is already in minor units here, do not divide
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
    dag_id="stg_likely_daily",
    schedule_interval="15 3 * * *",
    start_date=dt.datetime(2024, 1, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "likely"],
) as dag:
    stage = BashOperator(
        task_id="stage_likely",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_likely",
        bash_command="orbit validate --table orbit_staging.likely --date {{ ds }}",
    )

    stage >> validate
