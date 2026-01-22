"""Airflow DAG: daily staging refresh for treatment.

dana: keep this in sync with the matching sqlx model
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
    dag_id="stg_treatment_daily",
    schedule_interval="0 */6 * * *",
    start_date=dt.datetime(2024, 3, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "treatment"],
) as dag:
    stage = BashOperator(
        task_id="stage_treatment",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_treatment",
        bash_command="orbit validate --table orbit_staging.treatment --date {{ ds }}",
    )

    stage >> validate
