"""Spark aggregation job for event.

priya: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_event(date_str: str) -> None:
    """Roll amount up to country for event and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("event-agg")
    df = read_bq(spark, "orbit_staging.event")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.event_summary", mode="overwrite")
