"""Spark aggregation job for pattern.

sofia: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_pattern(date_str: str) -> None:
    """Roll amount up to segment for pattern and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("pattern-agg")
    df = read_bq(spark, "orbit_staging.pattern")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.pattern_summary", mode="overwrite")
