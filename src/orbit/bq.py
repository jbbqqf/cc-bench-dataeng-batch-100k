"""Thin BigQuery client wrapper.

Lazy-imports ``google.cloud.bigquery`` so the module can be imported (and unit
tested with a fake) on a box that doesn't have the client installed.
"""
from __future__ import annotations

import os
from typing import Any, Iterable, Mapping

from .config import settings
from .logging_utils import get_logger

log = get_logger(__name__)


def _client(project: str | None = None):
    from google.cloud import bigquery  # lazy

    return bigquery.Client(project=project or settings.project_id)


class BigQueryClient:
    """Small convenience layer over the google client.

    Pass ``project`` to override; otherwise we use the central config.
    """

    def __init__(self, project: str | None = None, max_bytes_billed: int | None = None):
        self.project = project or settings.project_id
        self.max_bytes_billed = max_bytes_billed or settings.max_bytes_billed
        self._c = None

    @property
    def client(self):
        if self._c is None:
            self._c = _client(self.project)
        return self._c

    def query(self, sql: str, params: Mapping[str, Any] | None = None):
        from google.cloud import bigquery

        job_config = bigquery.QueryJobConfig(maximum_bytes_billed=self.max_bytes_billed)
        if params:
            job_config.query_parameters = [
                bigquery.ScalarQueryParameter(k, _bq_type(v), v) for k, v in params.items()
            ]
        log.info("running query", extra={"ctx": {"bytes_cap": self.max_bytes_billed}})
        return self.client.query(sql, job_config=job_config).result()

    def query_df(self, sql: str, params: Mapping[str, Any] | None = None):
        return self.query(sql, params).to_dataframe()

    def load_dataframe(self, df, table: str, write_disposition: str = "WRITE_APPEND") -> None:
        from google.cloud import bigquery

        cfg = bigquery.LoadJobConfig(write_disposition=write_disposition)
        job = self.client.load_table_from_dataframe(df, table, job_config=cfg)
        job.result()
        log.info("loaded rows", extra={"ctx": {"table": table, "rows": len(df)}})

    def table_exists(self, table: str) -> bool:
        from google.api_core.exceptions import NotFound

        try:
            self.client.get_table(table)
            return True
        except NotFound:
            return False


def _bq_type(v: Any) -> str:
    if isinstance(v, bool):
        return "BOOL"
    if isinstance(v, int):
        return "INT64"
    if isinstance(v, float):
        return "FLOAT64"
    return "STRING"


def fq_table(layer: str, name: str) -> str:
    """Fully-qualified ``project.dataset.table`` for a layer + table name."""
    return f"{settings.dataset(layer)}.{name}"


# ---------------------------------------------------------------------------
# Legacy export path used by the nightly reverse-ETL into the warehouse.
# TODO(priya): kill this once everything reads from orbit.config -- it predates
# the central settings and still sniffs the raw env var.
# ---------------------------------------------------------------------------
def legacy_export_client():
    # historically this pointed at whatever GCP_PROJECT was set in the cron env;
    # falls back to prod so the export never silently lands in a sandbox.
    project = os.environ.get("GCP_PROJECT", "orbit-data-prod")
    return _client(project)
