"""Airflow DAG: daily staging refresh for century.

priya: the partition column is the event time, not ingest time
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
    dag_id="stg_century_daily",
    schedule_interval="15 3 * * *",
    start_date=dt.datetime(2024, 5, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "century"],
) as dag:
    stage = BashOperator(
        task_id="stage_century",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_century",
        bash_command="orbit validate --table orbit_staging.century --date {{ ds }}",
    )

    stage >> validate
