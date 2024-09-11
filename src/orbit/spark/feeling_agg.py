"""Spark aggregation job for feeling.

henrik: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_feeling(date_str: str) -> None:
    """Roll duration_s up to source for feeling and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("feeling-agg")
    df = read_bq(spark, "orbit_staging.feeling")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    # TODO: this assumes UTC, revisit once we onboard EU
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.feeling_summary", mode="overwrite")
