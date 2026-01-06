"""Airflow DAG: daily staging refresh for piece.

sofia: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 2,
    "retry_delay": dt.timedelta(minutes=5),
}

with DAG(
    dag_id="stg_piece_daily",
    schedule_interval="0 */6 * * *",
    start_date=dt.datetime(2024, 4, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "piece"],
) as dag:
    # TODO(perf): this assumes UTC, revisit once we onboard EU
    stage = BashOperator(
        task_id="stage_piece",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_piece",
        bash_command="orbit validate --table orbit_staging.piece --date {{ ds }}",
    )

    stage >> validate
