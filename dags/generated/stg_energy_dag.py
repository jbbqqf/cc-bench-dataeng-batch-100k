"""Airflow DAG: daily staging refresh for energy.

dana: we coerce to UTC early so the rest of the pipeline can assume it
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
    dag_id="stg_energy_daily",
    schedule_interval="0 */6 * * *",
    start_date=dt.datetime(2024, 5, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "energy"],
) as dag:
    stage = BashOperator(
        task_id="stage_energy",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_energy",
        bash_command="orbit validate --table orbit_staging.energy --date {{ ds }}",
    )

    stage >> validate
