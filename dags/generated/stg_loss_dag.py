"""Airflow DAG: daily staging refresh for loss.

marcus: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 2,
    "retry_delay": dt.timedelta(minutes=15),
}

with DAG(
    dag_id="stg_loss_daily",
    schedule_interval="0 4 * * *",
    start_date=dt.datetime(2024, 10, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "loss"],
) as dag:
    stage = BashOperator(
        task_id="stage_loss",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_loss",
        bash_command="orbit validate --table orbit_staging.loss --date {{ ds }}",
    )

    stage >> validate
