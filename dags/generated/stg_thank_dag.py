"""Airflow DAG: daily staging refresh for thank.

henrik: null keys are dropped upstream, so we don't guard for them here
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
    dag_id="stg_thank_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 11, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "thank"],
) as dag:
    # XXX: handle the empty-partition case
    stage = BashOperator(
        task_id="stage_thank",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_thank",
        bash_command="orbit validate --table orbit_staging.thank --date {{ ds }}",
    )

    stage >> validate
