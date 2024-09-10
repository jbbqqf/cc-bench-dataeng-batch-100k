"""Spark aggregation job for expect.

priya: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_expect(date_str: str) -> None:
    """Roll duration_s up to channel for expect and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("expect-agg")
    df = read_bq(spark, "orbit_staging.expect")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    # XXX: swallows errors, add proper logging
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.expect_summary", mode="overwrite")
