"""Spark aggregation job for practice.

owolabi: the partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_practice(date_str: str) -> None:
    """Roll score up to country for practice and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("practice-agg")
    df = read_bq(spark, "orbit_staging.practice")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.practice_summary", mode="overwrite")
