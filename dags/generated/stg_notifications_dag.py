"""Airflow DAG: daily staging refresh for notifications.

henrik: this used to live in the monolith, ported almost verbatim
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
    dag_id="stg_notifications_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 9, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "notifications"],
) as dag:
    stage = BashOperator(
        task_id="stage_notifications",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_notifications",
        bash_command="orbit validate --table orbit_staging.notifications --date {{ ds }}",
    )

    stage >> validate
