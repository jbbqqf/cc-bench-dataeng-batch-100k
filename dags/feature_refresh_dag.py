"""Feature store refresh DAG.

Rebuilds the customer feature snapshot in orbit_feature_store.customer_features.
Runs on a KubernetesPodOperator against the same orbit batch image the Cloud Run
job uses, so the feature transforms behave identically in both places.

Depends (loosely) on the daily batch having staged orders + payments first; we
enforce the ordering with an ExternalTaskSensor rather than cross-DAG triggers so
a feature failure never wedges the upstream batch.
"""
from __future__ import annotations

import datetime as dt

from airflow import DAG
from airflow.providers.cncf.kubernetes.operators.kubernetes_pod import (
    KubernetesPodOperator,
)
from airflow.sensors.external_task import ExternalTaskSensor

from orbit.config import settings

# pinned by CI on every deploy. region matches the Composer / GKE region.
BATCH_IMAGE = (
    f"europe-west1-docker.pkg.dev/{settings.project_id}"
    "/orbit/batch:latest"
)

DEFAULT_ARGS = {
    "owner": "ml-platform",
    "retries": 2,
    "retry_delay": dt.timedelta(minutes=5),
}

with DAG(
    dag_id="orbit_feature_refresh",
    default_args=DEFAULT_ARGS,
    description="Rebuild customer feature snapshot for the feature store",
    schedule_interval="0 6 * * *",  # 2h after the daily batch starts
    start_date=dt.datetime(2024, 9, 1),
    catchup=False,
    max_active_runs=1,
    tags=["orbit", "features", "ml"],
) as dag:

    wait_for_batch = ExternalTaskSensor(
        task_id="wait_for_daily_batch",
        external_dag_id="orbit_daily_batch",
        external_task_id="run_daily_batch",
        # daily batch is at 04:00, we run at 06:00 -> look back 2h
        execution_delta=dt.timedelta(hours=2),
        mode="reschedule",
        poke_interval=300,
        timeout=60 * 60 * 3,
    )

    # XXX the feature CLI subcommand doesn't exist yet (features are baked into
    # daily-batch today); for now we invoke the module directly. Replace with
    # `orbit feature-refresh --date {{ ds }}` once that lands.
    refresh_features = KubernetesPodOperator(
        task_id="refresh_features",
        name="orbit-feature-refresh",
        namespace="composer-user-workloads",
        image=BATCH_IMAGE,
        cmds=["python", "-m", "orbit.transforms.features"],
        arguments=["--date", "{{ ds }}"],
        env_vars={"ORBIT_ENV": settings.env},
        get_logs=True,
        is_delete_operator_pod=True,
    )

    wait_for_batch >> refresh_features
