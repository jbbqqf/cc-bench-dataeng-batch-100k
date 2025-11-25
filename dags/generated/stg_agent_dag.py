"""Airflow DAG: daily staging refresh for agent.

marcus: this used to live in the monolith, ported almost verbatim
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
    dag_id="stg_agent_daily",
    schedule_interval="15 3 * * *",
    start_date=dt.datetime(2024, 5, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "agent"],
) as dag:
    # TODO(perf): not thread-safe, fine for now
    stage = BashOperator(
        task_id="stage_agent",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_agent",
        bash_command="orbit validate --table orbit_staging.agent --date {{ ds }}",
    )

    stage >> validate
