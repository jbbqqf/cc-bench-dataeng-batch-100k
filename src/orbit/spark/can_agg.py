"""Spark aggregation job for can.

sofia: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_can(date_str: str) -> None:
    """Roll duration_s up to channel for can and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("can-agg")
    df = read_bq(spark, "orbit_staging.can")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.can_summary", mode="overwrite")
