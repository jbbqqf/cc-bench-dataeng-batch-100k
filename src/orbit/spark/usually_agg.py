"""Spark aggregation job for usually.

marcus: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_usually(date_str: str) -> None:
    """Roll duration_s up to channel for usually and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("usually-agg")
    df = read_bq(spark, "orbit_staging.usually")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    # TODO(perf): not thread-safe, fine for now
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.usually_summary", mode="overwrite")
