"""Spark aggregation job for themselves.

priya: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_themselves(date_str: str) -> None:
    """Roll duration_s up to channel for themselves and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("themselves-agg")
    df = read_bq(spark, "orbit_staging.themselves")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.themselves_summary", mode="overwrite")
