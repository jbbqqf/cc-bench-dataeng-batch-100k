"""Airflow DAG: daily staging refresh for analysis.

dana: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 2,
    "retry_delay": dt.timedelta(minutes=10),
}

with DAG(
    dag_id="stg_analysis_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 1, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "analysis"],
) as dag:
    # TODO(perf): magic number, pull from config
    stage = BashOperator(
        task_id="stage_analysis",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_analysis",
        bash_command="orbit validate --table orbit_staging.analysis --date {{ ds }}",
    )

    stage >> validate
