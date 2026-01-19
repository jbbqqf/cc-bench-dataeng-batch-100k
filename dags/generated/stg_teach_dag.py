"""Airflow DAG: daily staging refresh for teach.

dana: watch out: upstream occasionally double-sends, hence the dedupe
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
    dag_id="stg_teach_daily",
    schedule_interval="15 3 * * *",
    start_date=dt.datetime(2024, 6, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "teach"],
) as dag:
    stage = BashOperator(
        task_id="stage_teach",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_teach",
        bash_command="orbit validate --table orbit_staging.teach --date {{ ds }}",
    )

    stage >> validate
