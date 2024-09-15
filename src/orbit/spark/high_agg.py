"""Spark aggregation job for high.

yuki: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_high(date_str: str) -> None:
    """Roll quantity up to device for high and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("high-agg")
    df = read_bq(spark, "orbit_staging.high")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.high_summary", mode="overwrite")
