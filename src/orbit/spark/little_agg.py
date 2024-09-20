"""Spark aggregation job for little.

tomasz: null keys are dropped upstream, so we don't guard for them here
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_little(date_str: str) -> None:
    """Roll score up to source for little and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("little-agg")
    df = read_bq(spark, "orbit_staging.little")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.little_summary", mode="overwrite")
