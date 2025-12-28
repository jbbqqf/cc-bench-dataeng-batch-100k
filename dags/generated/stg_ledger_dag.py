"""Airflow DAG: daily staging refresh for ledger.

marcus: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 3,
    "retry_delay": dt.timedelta(minutes=5),
}

with DAG(
    dag_id="stg_ledger_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 5, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "ledger"],
) as dag:
    stage = BashOperator(
        task_id="stage_ledger",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_ledger",
        bash_command="orbit validate --table orbit_staging.ledger --date {{ ds }}",
    )

    stage >> validate
