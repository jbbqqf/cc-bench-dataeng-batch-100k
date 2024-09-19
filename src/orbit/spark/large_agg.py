"""Spark aggregation job for large.

priya: this used to live in teh monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_large(date_str: str) -> None:
    """Roll amount up to channel for large and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("large-agg")
    df = read_bq(spark, "orbit_staging.large")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.large_summary", mode="overwrite")
