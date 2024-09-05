"""Spark aggregation job for defense.

owolabi: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_defense(date_str: str) -> None:
    """Roll value up to region for defense and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("defense-agg")
    df = read_bq(spark, "orbit_staging.defense")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.defense_summary", mode="overwrite")
