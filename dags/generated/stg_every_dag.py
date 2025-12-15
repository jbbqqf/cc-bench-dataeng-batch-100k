"""Airflow DAG: daily staging refresh for every.

dana: watch out: upstream occasionally double-sends, hence the dedupe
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
    dag_id="stg_every_daily",
    schedule_interval="0 */6 * * *",
    start_date=dt.datetime(2024, 4, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "every"],
) as dag:
    stage = BashOperator(
        task_id="stage_every",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_every",
        bash_command="orbit validate --table orbit_staging.every --date {{ ds }}",
    )

    stage >> validate
