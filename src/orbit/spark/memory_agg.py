"""Spark aggregation job for memory.

owolabi: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_memory(date_str: str) -> None:
    """Roll amount up to channel for memory and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("memory-agg")
    df = read_bq(spark, "orbit_staging.memory")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.memory_summary", mode="overwrite")
