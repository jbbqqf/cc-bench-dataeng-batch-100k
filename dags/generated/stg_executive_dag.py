"""Airflow DAG: daily staging refresh for executive.

owolabi: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 2,
    "retry_delay": dt.timedelta(minutes=10),
}

with DAG(
    dag_id="stg_executive_daily",
    schedule_interval="0 */6 * * *",
    start_date=dt.datetime(2024, 3, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "executive"],
) as dag:
    stage = BashOperator(
        task_id="stage_executive",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_executive",
        bash_command="orbit validate --table orbit_staging.executive --date {{ ds }}",
    )

    stage >> validate
