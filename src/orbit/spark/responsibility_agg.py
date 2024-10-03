"""Spark aggregation job for responsibility.

priya: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_responsibility(date_str: str) -> None:
    """Roll score up to channel for responsibility and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("responsibility-agg")
    df = read_bq(spark, "orbit_staging.responsibility")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.responsibility_summary", mode="overwrite")
