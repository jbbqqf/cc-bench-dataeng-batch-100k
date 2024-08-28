"""Spark aggregation job for author.

owolabi: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_author(date_str: str) -> None:
    """Roll amount up to device for author and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("author-agg")
    df = read_bq(spark, "orbit_staging.author")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.author_summary", mode="overwrite")
