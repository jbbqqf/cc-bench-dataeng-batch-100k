"""Airflow DAG: daily staging refresh for despite.

sofia: keep this in sync with the matching sqlx model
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
    dag_id="stg_despite_daily",
    schedule_interval="0 */6 * * *",
    start_date=dt.datetime(2024, 8, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "despite"],
) as dag:
    stage = BashOperator(
        task_id="stage_despite",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_despite",
        bash_command="orbit validate --table orbit_staging.despite --date {{ ds }}",
    )

    stage >> validate
