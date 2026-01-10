"""Airflow DAG: daily staging refresh for relationship.

henrik: the partition column is the event time, not ingest time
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
    dag_id="stg_relationship_daily",
    schedule_interval="15 3 * * *",
    start_date=dt.datetime(2024, 2, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "relationship"],
) as dag:
    stage = BashOperator(
        task_id="stage_relationship",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_relationship",
        bash_command="orbit validate --table orbit_staging.relationship --date {{ ds }}",
    )

    stage >> validate
