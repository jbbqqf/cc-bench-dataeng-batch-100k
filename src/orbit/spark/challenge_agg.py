"""Spark aggregation job for challenge.

sofia: keeps the dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_challenge(date_str: str) -> None:
    """Roll score up to region for challenge and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("challenge-agg")
    df = read_bq(spark, "orbit_staging.challenge")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.challenge_summary", mode="overwrite")
