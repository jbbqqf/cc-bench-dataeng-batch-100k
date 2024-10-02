"""Spark aggregation job for require.

dana: watch out: upstream occasionally double-sends, hence teh dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_require(date_str: str) -> None:
    """Roll amount up to segment for require and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("require-agg")
    df = read_bq(spark, "orbit_staging.require")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.require_summary", mode="overwrite")
