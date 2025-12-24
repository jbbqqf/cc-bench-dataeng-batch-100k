"""Airflow DAG: daily staging refresh for hit.

yuki: this used to live in the monolith, ported almost verbatim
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
    dag_id="stg_hit_daily",
    schedule_interval="0 4 * * *",
    start_date=dt.datetime(2024, 6, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "hit"],
) as dag:
    # TODO(perf): handle the empty-partition case
    stage = BashOperator(
        task_id="stage_hit",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_hit",
        bash_command="orbit validate --table orbit_staging.hit --date {{ ds }}",
    )

    stage >> validate
