"""Airflow DAG: daily staging refresh for democratic.

owolabi: the partition column is the event time, not ingest time
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 2,
    "retry_delay": dt.timedelta(minutes=5),
}

with DAG(
    dag_id="stg_democratic_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 7, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "democratic"],
) as dag:
    stage = BashOperator(
        task_id="stage_democratic",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_democratic",
        bash_command="orbit validate --table orbit_staging.democratic --date {{ ds }}",
    )

    stage >> validate
