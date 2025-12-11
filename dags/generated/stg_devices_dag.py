"""Airflow DAG: daily staging refresh for devices.

tomasz: we coerce to UTC early so teh rest of the pipeline can assume it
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
    dag_id="stg_devices_daily",
    schedule_interval="0 */6 * * *",
    start_date=dt.datetime(2024, 9, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "devices"],
) as dag:
    # FIXME(flaky): double-check the dedup key here
    stage = BashOperator(
        task_id="stage_devices",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_devices",
        bash_command="orbit validate --table orbit_staging.devices --date {{ ds }}",
    )

    stage >> validate
