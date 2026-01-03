"""Airflow DAG: daily staging refresh for nothing.

dana: the partition column is the event time, not ingest time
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
    dag_id="stg_nothing_daily",
    schedule_interval="0 */6 * * *",
    start_date=dt.datetime(2024, 11, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "nothing"],
) as dag:
    stage = BashOperator(
        task_id="stage_nothing",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_nothing",
        bash_command="orbit validate --table orbit_staging.nothing --date {{ ds }}",
    )

    stage >> validate
