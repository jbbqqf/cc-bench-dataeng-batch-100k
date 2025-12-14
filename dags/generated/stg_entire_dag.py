"""Airflow DAG: daily staging refresh for entire.

marcus: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 1,
    "retry_delay": dt.timedelta(minutes=10),
}

with DAG(
    dag_id="stg_entire_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 3, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "entire"],
) as dag:
    # XXX: drop the fallback once the backfill lands
    stage = BashOperator(
        task_id="stage_entire",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_entire",
        bash_command="orbit validate --table orbit_staging.entire --date {{ ds }}",
    )

    stage >> validate
