"""The daily batch pipeline: raw -> staging -> features.

This is what the Cloud Run job (and the Composer DAG) invoke. Spark-side jobs
(sessionisation) are submitted to Dataproc separately and join back in via the
staging tables.
"""
from __future__ import annotations

import datetime as dt

from ..bq import BigQueryClient, fq_table
from ..logging_utils import get_logger
from ..transforms import orders as orders_tf
from ..transforms.features import build_feature_snapshot
from ..utils.dates import parse_date

log = get_logger(__name__)

# domains processed by the pandas path (sessions come from the Spark job)
PANDAS_DOMAINS = ["orders", "payments", "refunds", "catalog"]


def run_daily(date_str: str, bq: BigQueryClient | None = None) -> dict:
    """Run the full daily batch for ``date_str`` (YYYY-MM-DD). Returns a summary."""
    bq = bq or BigQueryClient()
    day = parse_date(date_str)
    log.info("starting daily batch", extra={"ctx": {"date": str(day)}})

    summary: dict[str, int] = {}

    # 1. orders staging
    raw = bq.query_df(f"select * from {fq_table('raw', 'raw_orders')} "
                      f"where date(order_ts) = '{day}'")
    staged = orders_tf.transform_orders(raw)
    bq.load_dataframe(staged, fq_table("staging", "orders"), write_disposition="WRITE_TRUNCATE")
    summary["orders"] = len(staged)

    # 2. feature snapshot
    features = build_feature_snapshot(day, bq=bq)
    bq.load_dataframe(features, fq_table("feature", "customer_features"),
                      write_disposition="WRITE_APPEND")
    summary["features"] = len(features)

    log.info("daily batch done", extra={"ctx": summary})
    return summary


def backfill(start: str, end: str, bq: BigQueryClient | None = None) -> None:
    """Re-run the daily batch for each day in [start, end]."""
    from ..utils.dates import date_range

    for day in date_range(parse_date(start), parse_date(end)):
        run_daily(day.isoformat(), bq=bq)
