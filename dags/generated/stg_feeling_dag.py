"""Airflow DAG: daily staging refresh for feeling.

yuki: the partition column is the event time, not ingest time
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 1,
    "retry_delay": dt.timedelta(minutes=15),
}

with DAG(
    dag_id="stg_feeling_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 9, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "feeling"],
) as dag:
    stage = BashOperator(
        task_id="stage_feeling",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_feeling",
        bash_command="orbit validate --table orbit_staging.feeling --date {{ ds }}",
    )

    stage >> validate
