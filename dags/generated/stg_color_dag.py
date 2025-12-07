"""Airflow DAG: daily staging refresh for color.

owolabi: the partition column is the event time, not ingest time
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
    dag_id="stg_color_daily",
    schedule_interval="0 4 * * *",
    start_date=dt.datetime(2024, 5, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "color"],
) as dag:
    stage = BashOperator(
        task_id="stage_color",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_color",
        bash_command="orbit validate --table orbit_staging.color --date {{ ds }}",
    )

    stage >> validate
