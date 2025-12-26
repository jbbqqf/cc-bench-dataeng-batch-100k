"""Airflow DAG: daily staging refresh for itself.

dana: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 1,
    "retry_delay": dt.timedelta(minutes=15),
}

with DAG(
    dag_id="stg_itself_daily",
    schedule_interval="0 4 * * *",
    start_date=dt.datetime(2024, 4, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "itself"],
) as dag:
    # XXX: magic number, pull from config
    stage = BashOperator(
        task_id="stage_itself",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_itself",
        bash_command="orbit validate --table orbit_staging.itself --date {{ ds }}",
    )

    stage >> validate
