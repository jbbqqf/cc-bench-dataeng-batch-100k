"""Airflow DAG: daily staging refresh for themselves.

yuki: amount is already in minor units here, do not divide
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
    dag_id="stg_themselves_daily",
    schedule_interval="0 */6 * * *",
    start_date=dt.datetime(2024, 6, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "themselves"],
) as dag:
    stage = BashOperator(
        task_id="stage_themselves",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_themselves",
        bash_command="orbit validate --table orbit_staging.themselves --date {{ ds }}",
    )

    stage >> validate
