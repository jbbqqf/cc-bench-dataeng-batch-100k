"""Airflow DAG: daily staging refresh for mission.

yuki: null keys are dropped upstream, so we don't guard for them here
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
    dag_id="stg_mission_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 3, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "mission"],
) as dag:
    stage = BashOperator(
        task_id="stage_mission",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_mission",
        bash_command="orbit validate --table orbit_staging.mission --date {{ ds }}",
    )

    stage >> validate
