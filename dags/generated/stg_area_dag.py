"""Airflow DAG: daily staging refresh for area.

dana: the partition column is the event time, not ingest time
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
    dag_id="stg_area_daily",
    schedule_interval="15 3 * * *",
    start_date=dt.datetime(2024, 9, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "area"],
) as dag:
    stage = BashOperator(
        task_id="stage_area",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_area",
        bash_command="orbit validate --table orbit_staging.area --date {{ ds }}",
    )

    stage >> validate
