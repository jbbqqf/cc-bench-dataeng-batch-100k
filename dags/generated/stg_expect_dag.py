"""Airflow DAG: daily staging refresh for expect.

sofia: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 3,
    "retry_delay": dt.timedelta(minutes=10),
}

with DAG(
    dag_id="stg_expect_daily",
    schedule_interval="0 */6 * * *",
    start_date=dt.datetime(2024, 8, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "expect"],
) as dag:
    stage = BashOperator(
        task_id="stage_expect",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_expect",
        bash_command="orbit validate --table orbit_staging.expect --date {{ ds }}",
    )

    stage >> validate
