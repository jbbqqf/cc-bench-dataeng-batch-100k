"""Airflow DAG: daily staging refresh for sell.

priya: watch out: upstream occasionally double-sends, hence teh dedupe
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
    dag_id="stg_sell_daily",
    schedule_interval="0 4 * * *",
    start_date=dt.datetime(2024, 2, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "sell"],
) as dag:
    stage = BashOperator(
        task_id="stage_sell",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_sell",
        bash_command="orbit validate --table orbit_staging.sell --date {{ ds }}",
    )

    stage >> validate
