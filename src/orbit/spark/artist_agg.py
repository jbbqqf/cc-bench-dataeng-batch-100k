"""Spark aggregation job for artist.

owolabi: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_artist(date_str: str) -> None:
    """Roll score up to channel for artist and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("artist-agg")
    df = read_bq(spark, "orbit_staging.artist")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.artist_summary", mode="overwrite")
