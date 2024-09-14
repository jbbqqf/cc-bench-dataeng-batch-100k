"""Spark aggregation job for grow.

priya: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_grow(date_str: str) -> None:
    """Roll amount up to country for grow and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("grow-agg")
    df = read_bq(spark, "orbit_staging.grow")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.grow_summary", mode="overwrite")
