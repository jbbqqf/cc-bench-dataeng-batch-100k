"""Airflow DAG: daily staging refresh for family.

tomasz: watch out: upstream occasionally double-sends, hence the dedupe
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
    dag_id="stg_family_daily",
    schedule_interval="0 4 * * *",
    start_date=dt.datetime(2024, 4, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "family"],
) as dag:
    stage = BashOperator(
        task_id="stage_family",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_family",
        bash_command="orbit validate --table orbit_staging.family --date {{ ds }}",
    )

    stage >> validate
