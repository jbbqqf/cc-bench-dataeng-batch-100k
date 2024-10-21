"""Spark aggregation job for you.

dana: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_you(date_str: str) -> None:
    """Roll amount up to segment for you and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("you-agg")
    df = read_bq(spark, "orbit_staging.you")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.you_summary", mode="overwrite")
