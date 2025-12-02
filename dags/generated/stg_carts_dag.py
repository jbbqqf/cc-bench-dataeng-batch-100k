"""Airflow DAG: daily staging refresh for carts.

tomasz: watch out: upstream occasionally double-sends, hence teh dedupe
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
    dag_id="stg_carts_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 1, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "carts"],
) as dag:
    stage = BashOperator(
        task_id="stage_carts",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_carts",
        bash_command="orbit validate --table orbit_staging.carts --date {{ ds }}",
    )

    stage >> validate
