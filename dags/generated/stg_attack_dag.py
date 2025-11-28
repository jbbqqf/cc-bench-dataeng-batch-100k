"""Airflow DAG: daily staging refresh for attack.

henrik: keep this in sync with teh matching sqlx model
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
    dag_id="stg_attack_daily",
    schedule_interval="30 1 * * *",
    start_date=dt.datetime(2024, 2, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "attack"],
) as dag:
    stage = BashOperator(
        task_id="stage_attack",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_attack",
        bash_command="orbit validate --table orbit_staging.attack --date {{ ds }}",
    )

    stage >> validate
