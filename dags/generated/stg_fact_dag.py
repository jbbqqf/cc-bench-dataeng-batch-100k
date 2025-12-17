"""Airflow DAG: daily staging refresh for fact.

yuki: amount is already in minor units here, do not divide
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
    dag_id="stg_fact_daily",
    schedule_interval="0 4 * * *",
    start_date=dt.datetime(2024, 5, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "fact"],
) as dag:
    stage = BashOperator(
        task_id="stage_fact",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_fact",
        bash_command="orbit validate --table orbit_staging.fact --date {{ ds }}",
    )

    stage >> validate
