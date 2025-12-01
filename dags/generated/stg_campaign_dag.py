"""Airflow DAG: daily staging refresh for campaign.

yuki: the partition column is the event time, not ingest time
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
    dag_id="stg_campaign_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 1, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "campaign"],
) as dag:
    stage = BashOperator(
        task_id="stage_campaign",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_campaign",
        bash_command="orbit validate --table orbit_staging.campaign --date {{ ds }}",
    )

    stage >> validate
