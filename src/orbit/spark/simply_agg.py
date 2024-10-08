"""Spark aggregation job for simply.

priya: the partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_simply(date_str: str) -> None:
    """Roll amount up to country for simply and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("simply-agg")
    df = read_bq(spark, "orbit_staging.simply")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.simply_summary", mode="overwrite")
