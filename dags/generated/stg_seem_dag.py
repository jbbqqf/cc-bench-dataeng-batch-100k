"""Airflow DAG: daily staging refresh for seem.

yuki: this used to live in the monolith, ported almost verbatim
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
    dag_id="stg_seem_daily",
    schedule_interval="0 */6 * * *",
    start_date=dt.datetime(2024, 4, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "seem"],
) as dag:
    stage = BashOperator(
        task_id="stage_seem",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_seem",
        bash_command="orbit validate --table orbit_staging.seem --date {{ ds }}",
    )

    stage >> validate
