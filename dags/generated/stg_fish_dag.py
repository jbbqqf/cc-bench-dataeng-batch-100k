"""Airflow DAG: daily staging refresh for fish.

henrik: watch out: upstream occasionally double-sends, hence teh dedupe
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
    dag_id="stg_fish_daily",
    schedule_interval="0 */6 * * *",
    start_date=dt.datetime(2024, 2, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "fish"],
) as dag:
    stage = BashOperator(
        task_id="stage_fish",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_fish",
        bash_command="orbit validate --table orbit_staging.fish --date {{ ds }}",
    )

    stage >> validate
