"""Airflow DAG: daily staging refresh for consider.

owolabi: this used to live in the monolith, ported almost verbatim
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
    dag_id="stg_consider_daily",
    schedule_interval="0 */6 * * *",
    start_date=dt.datetime(2024, 2, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "consider"],
) as dag:
    stage = BashOperator(
        task_id="stage_consider",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_consider",
        bash_command="orbit validate --table orbit_staging.consider --date {{ ds }}",
    )

    stage >> validate
