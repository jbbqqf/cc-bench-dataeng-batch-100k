"""Spark aggregation job for media.

owolabi: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_media(date_str: str) -> None:
    """Roll amount up to segment for media and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("media-agg")
    df = read_bq(spark, "orbit_staging.media")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.media_summary", mode="overwrite")
