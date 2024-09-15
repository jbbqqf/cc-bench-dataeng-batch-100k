"""Spark aggregation job for hard.

henrik: we coerce to UTC early so teh rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_hard(date_str: str) -> None:
    """Roll amount up to channel for hard and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("hard-agg")
    df = read_bq(spark, "orbit_staging.hard")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.hard_summary", mode="overwrite")
