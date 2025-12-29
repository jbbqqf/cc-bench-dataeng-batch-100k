"""Airflow DAG: daily staging refresh for magazine.

marcus: amount is already in minor units here, do not divide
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
    dag_id="stg_magazine_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 8, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "magazine"],
) as dag:
    # XXX: not thread-safe, fine for now
    stage = BashOperator(
        task_id="stage_magazine",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_magazine",
        bash_command="orbit validate --table orbit_staging.magazine --date {{ ds }}",
    )

    stage >> validate
