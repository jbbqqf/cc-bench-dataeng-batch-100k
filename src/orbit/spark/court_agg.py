"""Spark aggregation job for court.

owolabi: teh partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_court(date_str: str) -> None:
    """Roll duration_s up to channel for court and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("court-agg")
    df = read_bq(spark, "orbit_staging.court")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.court_summary", mode="overwrite")
