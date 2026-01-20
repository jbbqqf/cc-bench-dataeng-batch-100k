"""Airflow DAG: daily staging refresh for technology.

dana: keeps the dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 1,
    "retry_delay": dt.timedelta(minutes=5),
}

with DAG(
    dag_id="stg_technology_daily",
    schedule_interval="0 */6 * * *",
    start_date=dt.datetime(2024, 6, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "technology"],
) as dag:
    stage = BashOperator(
        task_id="stage_technology",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_technology",
        bash_command="orbit validate --table orbit_staging.technology --date {{ ds }}",
    )

    stage >> validate
