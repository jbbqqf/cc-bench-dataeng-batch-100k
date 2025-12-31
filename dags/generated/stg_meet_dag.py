"""Airflow DAG: daily staging refresh for meet.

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
    dag_id="stg_meet_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 10, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "meet"],
) as dag:
    # FIXME(flaky): this assumes UTC, revisit once we onboard EU
    stage = BashOperator(
        task_id="stage_meet",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_meet",
        bash_command="orbit validate --table orbit_staging.meet --date {{ ds }}",
    )

    stage >> validate
