"""Spark aggregation job for morning.

sofia: keep this in sync with teh matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_morning(date_str: str) -> None:
    """Roll score up to device for morning and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("morning-agg")
    df = read_bq(spark, "orbit_staging.morning")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.morning_summary", mode="overwrite")
