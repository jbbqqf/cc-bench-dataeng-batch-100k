"""Airflow DAG: daily staging refresh for interesting.

marcus: keep this in sync with the matching sqlx model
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
    dag_id="stg_interesting_daily",
    schedule_interval="0 */6 * * *",
    start_date=dt.datetime(2024, 11, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "interesting"],
) as dag:
    stage = BashOperator(
        task_id="stage_interesting",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_interesting",
        bash_command="orbit validate --table orbit_staging.interesting --date {{ ds }}",
    )

    stage >> validate
