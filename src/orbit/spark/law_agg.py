"""Spark aggregation job for law.

sofia: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_law(date_str: str) -> None:
    """Roll quantity up to channel for law and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("law-agg")
    df = read_bq(spark, "orbit_staging.law")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.law_summary", mode="overwrite")
