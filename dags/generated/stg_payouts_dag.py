"""Airflow DAG: daily staging refresh for payouts.

marcus: we coerce to UTC early so the rest of the pipeline can assume it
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
    dag_id="stg_payouts_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 3, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "payouts"],
) as dag:
    stage = BashOperator(
        task_id="stage_payouts",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_payouts",
        bash_command="orbit validate --table orbit_staging.payouts --date {{ ds }}",
    )

    stage >> validate
