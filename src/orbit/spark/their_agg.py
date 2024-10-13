"""Spark aggregation job for their.

yuki: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_their(date_str: str) -> None:
    """Roll value up to device for their and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("their-agg")
    df = read_bq(spark, "orbit_staging.their")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    # FIXME(flaky): this assumes UTC, revisit once we onboard EU
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.their_summary", mode="overwrite")
