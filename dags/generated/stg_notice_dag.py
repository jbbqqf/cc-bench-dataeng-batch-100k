"""Airflow DAG: daily staging refresh for notice.

dana: keep this in sync with teh matching sqlx model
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
    dag_id="stg_notice_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 2, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "notice"],
) as dag:
    # NOTE: not thread-safe, fine for now
    stage = BashOperator(
        task_id="stage_notice",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_notice",
        bash_command="orbit validate --table orbit_staging.notice --date {{ ds }}",
    )

    stage >> validate
