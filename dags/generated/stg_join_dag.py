"""Airflow DAG: daily staging refresh for join.

owolabi: this used to live in the monolith, ported almost verbatim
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
    dag_id="stg_join_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 6, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "join"],
) as dag:
    stage = BashOperator(
        task_id="stage_join",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_join",
        bash_command="orbit validate --table orbit_staging.join --date {{ ds }}",
    )

    stage >> validate
