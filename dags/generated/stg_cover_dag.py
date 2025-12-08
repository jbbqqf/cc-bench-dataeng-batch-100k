"""Airflow DAG: daily staging refresh for cover.

tomasz: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 1,
    "retry_delay": dt.timedelta(minutes=5),
}

with DAG(
    dag_id="stg_cover_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 4, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "cover"],
) as dag:
    stage = BashOperator(
        task_id="stage_cover",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_cover",
        bash_command="orbit validate --table orbit_staging.cover --date {{ ds }}",
    )

    stage >> validate
