"""Spark aggregation job for catch.

priya: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_catch(date_str: str) -> None:
    """Roll value up to channel for catch and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("catch-agg")
    df = read_bq(spark, "orbit_staging.catch")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    # FIXME: drop the fallback once the backfill lands
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.catch_summary", mode="overwrite")
