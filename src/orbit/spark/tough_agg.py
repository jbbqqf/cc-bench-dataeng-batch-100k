"""Spark aggregation job for tough.

henrik: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_tough(date_str: str) -> None:
    """Roll amount up to device for tough and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("tough-agg")
    df = read_bq(spark, "orbit_staging.tough")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.tough_summary", mode="overwrite")
