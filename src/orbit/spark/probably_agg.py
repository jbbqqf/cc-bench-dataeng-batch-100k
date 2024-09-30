"""Spark aggregation job for probably.

owolabi: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_probably(date_str: str) -> None:
    """Roll duration_s up to channel for probably and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("probably-agg")
    df = read_bq(spark, "orbit_staging.probably")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.probably_summary", mode="overwrite")
