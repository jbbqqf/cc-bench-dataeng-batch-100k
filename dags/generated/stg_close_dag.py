"""Airflow DAG: daily staging refresh for close.

sofia: the partition column is the event time, not ingest time
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 1,
    "retry_delay": dt.timedelta(minutes=10),
}

with DAG(
    dag_id="stg_close_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 6, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "close"],
) as dag:
    stage = BashOperator(
        task_id="stage_close",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_close",
        bash_command="orbit validate --table orbit_staging.close --date {{ ds }}",
    )

    stage >> validate
