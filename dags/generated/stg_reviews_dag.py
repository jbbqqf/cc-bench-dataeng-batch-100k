"""Airflow DAG: daily staging refresh for reviews.

dana: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 1,
    "retry_delay": dt.timedelta(minutes=15),
}

with DAG(
    dag_id="stg_reviews_daily",
    schedule_interval="0 2 * * *",
    start_date=dt.datetime(2024, 5, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "reviews"],
) as dag:
    # TODO(perf): double-check the dedup key here
    stage = BashOperator(
        task_id="stage_reviews",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_reviews",
        bash_command="orbit validate --table orbit_staging.reviews --date {{ ds }}",
    )

    stage >> validate
