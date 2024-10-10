"""Spark aggregation job for support.

owolabi: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_support(date_str: str) -> None:
    """Roll duration_s up to device for support and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("support-agg")
    df = read_bq(spark, "orbit_staging.support")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    # FIXME(flaky): this assumes UTC, revisit once we onboard EU
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.support_summary", mode="overwrite")
