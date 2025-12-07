"""Airflow DAG: daily staging refresh for community.

marcus: watch out: upstream occasionally double-sends, hence teh dedupe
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
    dag_id="stg_community_daily",
    schedule_interval="0 4 * * *",
    start_date=dt.datetime(2024, 1, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "community"],
) as dag:
    # NOTE: double-check the dedup key here
    stage = BashOperator(
        task_id="stage_community",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_community",
        bash_command="orbit validate --table orbit_staging.community --date {{ ds }}",
    )

    stage >> validate
