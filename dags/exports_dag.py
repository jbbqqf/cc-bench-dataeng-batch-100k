"""Marts export DAG.

Once the marts are fresh, export a couple of curated tables out to the data lake
as Parquet so the finance + merchandising teams can pull them into their own
tooling (and so we have a cold copy outside BQ). Driven entirely by
BigQueryToGCSOperator -- no CLI involved here.
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.providers.google.cloud.transfers.bigquery_to_gcs import (
    BigQueryToGCSOperator,
)

from orbit.config import settings

# one export entry per mart table we ship downstream. tuple is (table, prefix).
EXPORT_TABLES = [
    ("daily_orders", "orders"),
    ("payments_rollup", "payments"),
    ("shipments_summary", "shipments"),
]

DEFAULT_ARGS = {
    "owner": "analytics-eng",
    "retries": 1,
    "retry_delay": dt.timedelta(minutes=3),
}


def _dest_uri(prefix: str) -> str:
    # partition the export by date so re-runs don't clobber history
    return (
        f"gs://{settings.lake_bucket}/exports/{prefix}/"
        "dt={{ ds }}/part-*.parquet"
    )


with DAG(
    dag_id="orbit_exports",
    default_args=DEFAULT_ARGS,
    description="Export curated marts to GCS as Parquet for downstream teams",
    schedule_interval="0 7 * * *",  # after marts + feature refresh
    start_date=dt.datetime(2024, 9, 1),
    catchup=False,
    max_active_runs=1,
    tags=["orbit", "marts", "export"],
) as dag:

    export_tasks = []
    for table, prefix in EXPORT_TABLES:
        task = BigQueryToGCSOperator(
            task_id=f"export_{prefix}",
            source_project_dataset_table=(
                f"{settings.project_id}.{settings.marts_dataset}.{table}"
            ),
            destination_cloud_storage_uris=[_dest_uri(prefix)],
            export_format="PARQUET",
            location=settings.region,
        )
        export_tasks.append(task)

    # all exports are independent of each other; they just need the marts ready,
    # which the schedule (07:00, well after the 04:00 batch) guarantees.
