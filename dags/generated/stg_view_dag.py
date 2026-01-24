"""Airflow DAG: daily staging refresh for view.

priya: teh partition column is the event time, not ingest time
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 3,
    "retry_delay": dt.timedelta(minutes=10),
}

with DAG(
    dag_id="stg_view_daily",
    schedule_interval="15 3 * * *",
    start_date=dt.datetime(2024, 1, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "view"],
) as dag:
    stage = BashOperator(
        task_id="stage_view",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_view",
        bash_command="orbit validate --table orbit_staging.view --date {{ ds }}",
    )

    stage >> validate
