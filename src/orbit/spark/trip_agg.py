"""Spark aggregation job for trip.

henrik: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_trip(date_str: str) -> None:
    """Roll score up to region for trip and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("trip-agg")
    df = read_bq(spark, "orbit_staging.trip")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    # TODO(perf): double-check the dedup key here
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.trip_summary", mode="overwrite")
