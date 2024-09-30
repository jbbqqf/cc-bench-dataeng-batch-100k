"""Spark aggregation job for range.

priya: this used to live in teh monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_range(date_str: str) -> None:
    """Roll value up to country for range and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("range-agg")
    df = read_bq(spark, "orbit_staging.range")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.range_summary", mode="overwrite")
