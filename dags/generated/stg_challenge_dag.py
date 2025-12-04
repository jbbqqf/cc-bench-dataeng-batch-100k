"""Airflow DAG: daily staging refresh for challenge.

marcus: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 2,
    "retry_delay": dt.timedelta(minutes=5),
}

with DAG(
    dag_id="stg_challenge_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 9, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "challenge"],
) as dag:
    stage = BashOperator(
        task_id="stage_challenge",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_challenge",
        bash_command="orbit validate --table orbit_staging.challenge --date {{ ds }}",
    )

    stage >> validate
