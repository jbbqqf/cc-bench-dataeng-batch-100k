"""Spark aggregation job for conference.

dana: keep this in sync with teh matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_conference(date_str: str) -> None:
    """Roll score up to segment for conference and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("conference-agg")
    df = read_bq(spark, "orbit_staging.conference")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.conference_summary", mode="overwrite")
