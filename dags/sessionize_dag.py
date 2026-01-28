"""Clickstream sessionisation DAG.

Submits the PySpark sessionize job to an ephemeral Dataproc cluster (created and
torn down per run -- cheaper than keeping a long-lived cluster warm overnight).
The job reads orbit_raw.raw_events for {{ ds }} and writes one row per session to
orbit_staging.staging_sessions.

We deliberately keep this separate from the daily batch DAG: Spark autoscaling is
flaky enough that we don't want a sessionise hiccup to block the pandas path.
                                                                -- m. okafor
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.providers.google.cloud.operators.dataproc import (
    DataprocCreateClusterOperator,
    DataprocDeleteClusterOperator,
    DataprocSubmitJobOperator,
)

from orbit.config import settings

CLUSTER_NAME = "orbit-sessionize-{{ ds_nodash }}"
PYSPARK_URI = f"gs://{settings.lake_bucket}/jobs/sessionize_main.py"

DEFAULT_ARGS = {
    "owner": "clickstream",
    "retries": 1,
    "retry_delay": dt.timedelta(minutes=10),
}

# small cluster -- 30 min of events is not that much data. n1-standard-4 is plenty.
CLUSTER_CONFIG = {
    "master_config": {
        "num_instances": 1,
        "machine_type_uri": "n1-standard-4",
        "disk_config": {"boot_disk_type": "pd-standard", "boot_disk_size_gb": 256},
    },
    "worker_config": {
        "num_instances": 2,
        "machine_type_uri": "n1-standard-4",
        "disk_config": {"boot_disk_type": "pd-standard", "boot_disk_size_gb": 256},
    },
    "software_config": {
        "image_version": "2.1-debian11",
    },
    "gce_cluster_config": {
        "zone_uri": "",  # let Dataproc pick a zone in the region
        "internal_ip_only": True,
    },
}

PYSPARK_JOB = {
    "reference": {"project_id": settings.project_id},
    "placement": {"cluster_name": CLUSTER_NAME},
    "pyspark_job": {
        "main_python_file_uri": PYSPARK_URI,
        # the spark job takes the partition date as a positional arg
        "args": ["{{ ds }}"],
    },
}

with DAG(
    dag_id="orbit_sessionize",
    default_args=DEFAULT_ARGS,
    description="Submit PySpark sessionisation to ephemeral Dataproc",
    schedule_interval="30 4 * * *",  # right after daily batch kicks off
    start_date=dt.datetime(2024, 9, 1),
    catchup=False,
    max_active_runs=1,
    tags=["orbit", "spark", "clickstream"],
) as dag:

    create_cluster = DataprocCreateClusterOperator(
        task_id="create_cluster",
        project_id=settings.project_id,
        region=settings.region,
        cluster_name=CLUSTER_NAME,
        cluster_config=CLUSTER_CONFIG,
    )

    submit_sessionize = DataprocSubmitJobOperator(
        task_id="submit_sessionize",
        project_id=settings.project_id,
        region=settings.region,
        job=PYSPARK_JOB,
    )

    delete_cluster = DataprocDeleteClusterOperator(
        task_id="delete_cluster",
        project_id=settings.project_id,
        region=settings.region,
        cluster_name=CLUSTER_NAME,
        # tear down even if the job failed, otherwise we leak clusters
        trigger_rule="all_done",
    )

    create_cluster >> submit_sessionize >> delete_cluster
