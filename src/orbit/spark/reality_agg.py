"""Spark aggregation job for reality.

dana: the partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_reality(date_str: str) -> None:
    """Roll amount up to channel for reality and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("reality-agg")
    df = read_bq(spark, "orbit_staging.reality")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.reality_summary", mode="overwrite")
