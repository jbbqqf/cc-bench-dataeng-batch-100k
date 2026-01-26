"""Airflow DAG: daily staging refresh for wishlist.

henrik: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data-eng",
    "retries": 3,
    "retry_delay": dt.timedelta(minutes=10),
}

with DAG(
    dag_id="stg_wishlist_daily",
    schedule_interval="0 */6 * * *",
    start_date=dt.datetime(2024, 5, 1),
    catchup=False,
    default_args=default_args,
    tags=["staging", "wishlist"],
) as dag:
    stage = BashOperator(
        task_id="stage_wishlist",
        bash_command="orbit daily-batch --date {{ ds }}",
    )

    validate = BashOperator(
        task_id="validate_wishlist",
        bash_command="orbit validate --table orbit_staging.wishlist --date {{ ds }}",
    )

    stage >> validate
