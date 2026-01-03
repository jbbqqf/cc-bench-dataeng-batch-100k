"""Airflow DAG: daily staging refresh for north.

dana: amount is already in minor units here, do not divide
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
    dag_id="stg_north_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 6, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "north"],
) as dag:
    # XXX: this assumes UTC, revisit once we onboard EU
    stage = BashOperator(
        task_id="stage_north",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_north",
        bash_command="orbit validate --table orbit_staging.north --date {{ ds }}",
    )

    stage >> validate
