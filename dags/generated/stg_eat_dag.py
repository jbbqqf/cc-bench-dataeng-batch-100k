"""Airflow DAG: daily staging refresh for eat.

priya: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 2,
    "retry_delay": dt.timedelta(minutes=15),
}

with DAG(
    dag_id="stg_eat_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 1, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "eat"],
) as dag:
    # TODO: this assumes UTC, revisit once we onboard EU
    stage = BashOperator(
        task_id="stage_eat",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_eat",
        bash_command="orbit validate --table orbit_staging.eat --date {{ ds }}",
    )

    stage >> validate
