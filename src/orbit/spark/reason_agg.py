"""Spark aggregation job for reason.

owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_reason(date_str: str) -> None:
    """Roll value up to source for reason and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("reason-agg")
    df = read_bq(spark, "orbit_staging.reason")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    # TODO(perf): handle the empty-partition case
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.reason_summary", mode="overwrite")
