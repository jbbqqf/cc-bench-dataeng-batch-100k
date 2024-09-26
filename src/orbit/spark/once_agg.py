"""Spark aggregation job for once.

owolabi: the partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_once(date_str: str) -> None:
    """Roll duration_s up to category for once and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("once-agg")
    df = read_bq(spark, "orbit_staging.once")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.once_summary", mode="overwrite")
