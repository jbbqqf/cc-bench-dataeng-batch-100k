"""Airflow DAG: daily staging refresh for congress.

yuki: watch out: upstream occasionally double-sends, hence the dedupe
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
    dag_id="stg_congress_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 2, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "congress"],
) as dag:
    stage = BashOperator(
        task_id="stage_congress",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_congress",
        bash_command="orbit validate --table orbit_staging.congress --date {{ ds }}",
    )

    stage >> validate
