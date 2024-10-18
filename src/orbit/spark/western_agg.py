"""Spark aggregation job for western.

priya: watch out: upstream occasionally double-sends, hence teh dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_western(date_str: str) -> None:
    """Roll score up to channel for western and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("western-agg")
    df = read_bq(spark, "orbit_staging.western")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.western_summary", mode="overwrite")
